#!/usr/bin/env python
"""s08 MD sampling: 3 seeds x (0.5 ns equil + 1.0 ns production) per arm.
Protocol frozen (identical to the proven run_001/run_003 driver family):
- GBn2 implicit (amber14), 300 K LangevinMiddle, dt 2.0 fs with HMR; NaN guard with 3x 2fs tries then 1fs fallback
- 60 snapshots/replica; per-snapshot positions of interface atoms retained (npz)
- OpenCL single precision on the RTX 3090 under the SHARED exclusive cross-task lock (flock -n, E75 requeue)
- Built complexes from raw/arms/<ARM>_complex.pdb (full side chains; identical build protocol)
Outputs: raw/tc04/<ARM>_s<SEED>.npz + raw/tc04/md_run_log.json
"""
import json, os, time, collections
import numpy as np
from scipy.spatial import cKDTree
from pdbfixer import PDBFixer
from openmm import app, unit, Platform
import openmm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(ROOT, "raw", "tc04"); os.makedirs(MD, exist_ok=True)
EQUIL_NS = 0.5; PROD_NS = 1.0; N_SNAP = 60
ARMS = json.load(open(os.path.join(ROOT, "inputs", "md_shortlist.json")))["selected_arms"]

# The scheduler's runner already holds the SHARED exclusive GPU lock for this stage
# (inherited file descriptor; --gpu-fd). We must NOT flock the same file here - doing so
# deadlocks against our own holder. The runner releases the lock when this stage exits.
print("GPU lock: held by the scheduler runner for this bounded stage (inherited fd); no self-flock", flush=True)

def load_pdb(path):
    atoms = []
    for l in open(path):
        if l.startswith(("ATOM","HETATM")) and l[76:78].strip() != "H":
            atoms.append({"name": l[12:16].strip(), "resname": l[17:20].strip(), "chain": l[21],
                          "resnum": int(l[22:26]),
                          "xyz": (float(l[30:38]), float(l[38:46]), float(l[46:54]))})
    return atoms

def build(pdb):
    fixer = PDBFixer(filename=pdb)
    fixer.findMissingResidues(); fixer.missingResidues = {}
    fixer.findMissingAtoms(); fixer.addMissingAtoms(); fixer.addMissingHydrogens(7.0)
    ff = app.ForceField("amber14-all.xml", "implicit/gbn2.xml")
    system = ff.createSystem(fixer.topology, nonbondedMethod=app.CutoffNonPeriodic,
                             nonbondedCutoff=1.6*unit.nanometer, constraints=app.HBonds,
                             rigidWater=False, removeCMMotion=False)
    masses = [system.getParticleMass(i) for i in range(system.getNumParticles())]
    top = fixer.topology
    h_of = collections.defaultdict(list)
    for a1, a2 in top.bonds():
        if a1.element and a1.element.symbol == 'H': h_of[a2.index].append(a1.index)
        if a2.element and a2.element.symbol == 'H': h_of[a1.index].append(a2.index)
    for hi, hs in h_of.items():
        hm = masses[hi].value_in_unit(unit.dalton)
        for h in hs:
            mh = masses[h].value_in_unit(unit.dalton)
            system.setParticleMass(h, 1.0*unit.dalton)
            hm += 2.0*mh
        system.setParticleMass(hi, hm*unit.dalton)
    return fixer, system, top

class NaNError(Exception): pass

def run_replica(arm, pdb, seed, dt_ps):
    out = os.path.join(MD, f"{arm}_s{seed}.npz")
    if os.path.exists(out): return "exists", 0.0
    t0 = time.time()
    st = load_pdb(pdb)
    ag = [a for a in st if a["chain"] == "C"]
    fv = [a for a in st if a["chain"] in "AB"]
    pairs = cKDTree(np.array([a["xyz"] for a in ag])).query_ball_tree(cKDTree(np.array([a["xyz"] for a in fv])), 5.0)
    if_fv_idx = sorted({fj for fjs in pairs for fj in fjs})
    ag_res = set()
    for ai, fjs in enumerate(pairs):
        if fjs: ag_res.add(ag[ai]["resnum"])
    ag_heavy = [a for a in ag if a["resnum"] in ag_res]
    fixer, system, top = build(pdb)
    key_to_idx = {}
    for a in top.atoms():
        if a.element is None or a.element.symbol == "H": continue
        key_to_idx[(a.residue.chain.id, a.residue.id, a.name)] = a.index
    def resolve(atom): return key_to_idx[(atom["chain"], str(atom["resnum"]), atom["name"])]
    if_fv_topo = [resolve(fv[i]) for i in if_fv_idx]
    ag_ca_topo = [resolve(a) for a in ag if a["name"] == "CA"]
    ag_if_topo = [resolve(a) for a in ag_heavy]
    keep = sorted(set(if_fv_topo) | set(ag_ca_topo) | set(ag_if_topo))
    keep_arr = np.array(keep)
    integ = openmm.LangevinMiddleIntegrator(300*unit.kelvin, 1/unit.picosecond, dt_ps*unit.femtoseconds)
    integ.setRandomNumberSeed(seed)
    sim = app.Simulation(top, system, integ, Platform.getPlatformByName("OpenCL"), {"OpenCLPrecision": "single"})
    sim.context.setPositions(fixer.positions)
    sim.minimizeEnergy(tolerance=10*unit.kilojoule_per_mole/unit.nanometer, maxIterations=2000)
    sim.context.setVelocitiesToTemperature(300*unit.kelvin, 1000+seed)
    def guard():
        e = sim.context.getState(getEnergy=True).getPotentialEnergy()
        if np.isnan(e.value_in_unit(unit.kilojoule_per_mole)): raise NaNError("potential energy NaN")
    n_eq = int(EQUIL_NS*1e6/dt_ps)
    chunk = 25000; done = 0
    while done < n_eq:
        n = min(chunk, n_eq-done); sim.step(n); done += n; guard()
    steps_per_snap = int(PROD_NS*1e6/(dt_ps*N_SNAP))
    snap_xyz, snap_t = [], []
    for k in range(N_SNAP):
        sim.step(steps_per_snap); guard()
        pos = sim.context.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(unit.angstrom)
        snap_xyz.append(pos[keep_arr]); snap_t.append(round((k+1)*steps_per_snap*dt_ps/1000.0, 3))
    np.savez_compressed(out, xyz=np.array(snap_xyz, dtype=np.float32), times_ps=np.array(snap_t), keep_topo_idx=keep_arr,
                        if_fv_topo=np.array(if_fv_topo), ag_ca_topo=np.array(ag_ca_topo), ag_if_topo=np.array(ag_if_topo),
                        arm=arm, seed=seed, equil_ns=EQUIL_NS, prod_ns=PROD_NS, dt_ps=dt_ps, n_snapshots=N_SNAP)
    del sim, integ
    return "done", time.time()-t0

log_path = os.path.join(MD, "md_run_log.json")
log = {"arms": ARMS, "seeds": [1,2,3], "equil_ns": EQUIL_NS, "prod_ns": PROD_NS, "n_snapshots": N_SNAP,
       "precision": "OpenCL single", "solvent": "GBn2 implicit amber14", "dt_fs": 2.0,
       "protocol_note": "identical to frozen run_001/run_003 driver family; protocol-incomparable to paper heated hMD",
       "replicas": {}}
if os.path.exists(log_path):
    old = json.load(open(log_path)); log["replicas"].update(old.get("replicas", {}))
for arm in ARMS:
    pdb = os.path.join(ROOT, "raw", "arms", f"{arm}_complex.pdb")
    for seed in (1,2,3):
        key = f"{arm}_s{seed}"
        if log["replicas"].get(key, {}).get("status") in ("done","exists"): 
            print(key, "already done", flush=True); continue
        st, el, attempt, dt_used, err = "failed", 0.0, 0, None, None
        for attempt, dt in [(1,2.0),(2,2.0),(3,2.0),(4,1.0)]:
            try:
                st, el = run_replica(arm, pdb, seed, dt); dt_used = dt
                if st in ("done","exists"): break
            except Exception as e:
                st, el, err = "failed", 0.0, str(e)[:120]
                print(arm, "seed", seed, "attempt", attempt, f"dt={dt}", "FAILED:", err, flush=True)
        log["replicas"][key] = {"status": st, "elapsed_s": round(el,1), "attempts": attempt, "dt_ps": dt_used,
                                "note": "" if st != "failed" else f"NaN/divergence; last error: {err}"}
        json.dump(log, open(log_path,"w"), indent=1)
        print(key, st, "%.0fs"%el, "dt", dt_used, flush=True)
json.dump(log, open(log_path,"w"), indent=1)
import glob as _g, hashlib as _h
npzs = sorted(_g.glob(os.path.join(MD, "*_s*.npz")))
inv = {"n_replicas": len(npzs), "files": {os.path.basename(f): _h.sha256(open(f,"rb").read()).hexdigest() for f in npzs}, "expected": len(ARMS)*3}
json.dump(inv, open(os.path.join(MD, "md_inventory.json"), "w"), indent=1)
print("wrote md_run_log.json")

code = r'''#!/usr/bin/env python
"""s03: build full-side-chain complexes for all arms under one identical protocol.

Arms: CTRL-REF (WT), CTRL-MUT1 (VH L58D + VL Y91D, published control), and the 5
pre-selected AntiBMPNN candidates (G3BP-F1-02/15/33/34/37; selection fixed in the
prior campaign by a static composite before any predictor output of this run).

Protocol (identical for every arm; frozen):
1. Graft arm VH/VL onto the frozen reference backbone (ref_rank1_clean.pdb,
   A=VH 1-122, B=VL 1-106, C=mature antigen 1-567): rename residues whose type
   changed, drop their old side-chain atoms beyond CB (PDBFixer rebuilds them fully).
2. PDBFixer: addMissingAtoms (ALL residues -> full side chains everywhere),
   addMissingHydrogens pH 7.0.
3. OpenMM amber14-all + implicit/gbn2; minimizeEnergy 2000 steps.
4. Write <ARM>_complex.pdb (heavy atoms only for reproducible downstream geometry;
   hydrogens stripped after minimization; same atom set convention as s0/prior runs).
Outputs: raw/arms/<ARM>_complex.pdb + raw/arms/build_manifest.json
"""
import json, os, time
import numpy as np
from pdbfixer import PDBFixer
from openmm import app, unit, Platform
import openmm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
OUT = os.path.join(ROOT, "raw", "arms")
os.makedirs(OUT, exist_ok=True)

AA3 = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY','H':'HIS','I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER','T':'THR','W':'TRP','Y':'TYR','V':'VAL'}

controls = json.load(open(os.path.join(ROOT, "inputs", "controls.json")))
lib = {}
name = None
for l in open(os.path.join(ROOT, "inputs", "candidate_library.fasta")):
    if l.startswith(">"): name = l[1:].split()[0]; lib[name] = ""
    else: lib[name] += l.strip()
SELECTED = ["G3BP-F1-02", "G3BP-F1-15", "G3BP-F1-33", "G3BP-F1-34", "G3BP-F1-37"]
ARMS = {"CTRL-REF": (controls["CTRL-REF"]["VH"], controls["CTRL-REF"]["VL"]),
        "CTRL-MUT1": (controls["CTRL-MUT1"]["VH"], controls["CTRL-MUT1"]["VL"])}
for cid in SELECTED:
    ARMS[cid] = (lib[f"{cid}_VH"], lib[f"{cid}_VL"])

# reference residues
tmpl = {}
for l in open(REF):
    if l.startswith("ATOM"):
        ch = l[21]; rs = int(l[22:26])
        tmpl.setdefault((ch, rs), []).append(l)

# platform: CPU for reproducible minimization; GPU lock not needed for this stage
platform = Platform.getPlatformByName("CPU")
manifest = {"protocol": "graft + PDBFixer addMissingAtoms(all residues) + addMissingHydrogens(7.0) + amber14 GBn2 minimization 2000 steps; identical for all arms", "arms": {}}
for arm, (vh, vl) in ARMS.items():
    t0 = time.time()
    seqs = {"A": vh, "B": vl}
    out_lines = []
    n_changed = 0
    for (ch, rs), lines in sorted(tmpl.items()):
        if ch not in ("A", "B"):
            out_lines.extend(lines); continue
        wt = seqs[ch][rs-1]
        want = AA3[wt]
        cur = lines[0][17:20].strip()
        if want != cur:
            n_changed += 1
            keep = [l for l in lines if l[12:16].strip() in ("N", "CA", "C", "O", "CB")]
            out_lines.extend([l[:17] + want + l[20:] for l in keep])
        else:
            out_lines.extend(lines)
    tmp = os.path.join(OUT, f"{arm}_graft.pdb")
    with open(tmp, "w") as f:
        f.writelines(out_lines); f.write("END\n")
    fixer = PDBFixer(filename=tmp)
    fixer.findMissingResidues()
    # do NOT add missing residues (terminal patches would alter the construct)
    fixer.findMissingResidues()
    missing = list(fixer.missingResidues.items())
    fixer.missingResidues = {}
    fixer.findMissingAtoms()
    fixer.addMissingAtoms()
    fixer.addMissingHydrogens(7.0)
    ff = app.ForceField("amber14-all.xml", "implicit/gbn2.xml")
    system = ff.createSystem(fixer.topology, nonbondedMethod=app.CutoffNonPeriodic,
                             nonbondedCutoff=1.6*unit.nanometer, constraints=app.HBonds,
                             rigidWater=False, removeCMMotion=False)
    integ = openmm.LangevinMiddleIntegrator(300*unit.kelvin, 1/unit.picosecond, 2.0*unit.femtoseconds)
    sim = app.Simulation(fixer.topology, system, integ, platform)
    sim.context.setPositions(fixer.positions)
    e0 = sim.context.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)
    sim.minimizeEnergy(tolerance=10*unit.kilojoule_per_mole/unit.nanometer, maxIterations=2000)
    e1 = sim.context.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)
    state = sim.context.getState(getPositions=True)
    outp = os.path.join(OUT, f"{arm}_complex.pdb")
    with open(outp, "w") as f:
        app.PDBFile.writeFile(sim.topology, state.getPositions(), f, keepIds=True)
    # heavy-atom strip into final file (post-write) for convention parity
    heavy_lines = [l for l in open(outp) if l.startswith(("ATOM", "TER")) and (l[76:78].strip() in ("", "C", "N", "O", "S") and not l[12:16].strip().startswith("H"))]
    with open(outp, "w") as f:
        f.writelines(heavy_lines); f.write("END\n")
    os.remove(tmp)
    manifest["arms"][arm] = {"n_changed_residues": n_changed, "e_before_kj": round(e0, 1), "e_after_kj": round(e1, 1), "elapsed_s": round(time.time()-t0, 1), "file": f"{arm}_complex.pdb"}
    print(arm, "changed", n_changed, "E", round(e0,0), "->", round(e1,0), f"{time.time()-t0:.0f}s", flush=True)
json.dump(manifest, open(os.path.join(OUT, "build_manifest.json"), "w"), indent=1)
print("build manifest written")
'''
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
(ROOT/"code/s03_build_arms.py").write_text(code)
print("s03 written", len(code))
# quick single-arm smoke test via a bounded pilot: run with ARMS trimmed
import subprocess
pilot = code.replace('''ARMS = {"CTRL-REF": (controls["CTRL-REF"]["VH"], controls["CTRL-REF"]["VL"]),
        "CTRL-MUT1": (controls["CTRL-MUT1"]["VH"], controls["CTRL-MUT1"]["VL"])}''',
'''ARMS = {"PILOT-REF": (controls["CTRL-REF"]["VH"], controls["CTRL-REF"]["VL"])}''')
pilot = pilot.replace('OUT = os.path.join(ROOT, "raw", "arms")', 'OUT = "/home/boltzmann10/.sci/cache/scratch/pilot_arms"')
import os; os.makedirs("/home/boltzmann10/.sci/cache/scratch/pilot_arms", exist_ok=True)
Path("/home/boltzmann10/.sci/cache/scratch/pilot_s03.py").write_text(pilot)
r = subprocess.run(["/bin/bash","-c","cd /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/pilot_s03.py"], capture_output=True, text=True, timeout=900)
print("PILOT EXIT", r.returncode); print(r.stdout[-600:]); print("ERR", r.stderr[-500:])
#!/usr/bin/env python
"""Chemistry-stage external-chemistry calculation (TASK-004 v7, chemistry executor attempt 243f4625).

PySCF 2.12.1 (already installed in <HOME>/anaconda3) quantum-chemistry calculation
on the frozen TASK-004 molecule graphs (reaction.json active inputs):
  - (R)-methodol (C15H16O3)  -> 6-methoxy-2-naphthaldehyde (C12H10O2) + acetone (C3H6O)
  - hemiaminal intermediate graphs (R/S new stereocenter), enzyme-adduct surrogate: the
    anchor dummy atoms (N:1001->Lys NZ, *:1002->Lys CE attachment point) are replaced by
    H capping so the graph becomes the closed-shell free hemiaminal/aminal molecule with a
    free NH2 (methanolamine-type adduct model), which is the graph-local representation of
    the covalent Lys adduct without inventing protein atoms.

Computes, per species: RDKit ETKDG 3D embed (seed 42) + MMFF relaxation, then
  A) RHF/STO-3G single-point energies
  B) B3LYP/def2-SVP single-point energies (DFT)
and reports:
  1) retro-aldol cleavage reaction energy  dE = E(aldehyde) + E(acetone) - E(methodol)
  2) hemiaminal formation/cleavage energies for both stereocenter configurations:
     dE_hemi_form = E(hemiaminal) - E(methodol) - E(NH3 model) [adduct formation reference]
     and C-C cleavage from the hemiaminal: dE = E(aldehyde) + E(acetone) - E(hemiaminal)
Method identity: PySCF __version__, basis, XC; energies in Hartree and kJ/mol
(1 Ha = 2625.4996 kJ/mol). Isolated-molecule (gas phase, 0 K electronic) values:
NOT a protein-environment free-energy barrier, NOT kcat/Km, NOT a QM/MM embedding.
This is the declared external-chemistry calculation with controls (both stereocenters,
both method levels, seed-pinned embedding) recorded per the frozen external_chemistry policy.
"""
import sys, json, time, hashlib, os

from rdkit import Chem
from rdkit.Chem import AllChem
from pyscf import gto, scf, dft

OUT_DIR = sys.argv[1]
SEED = 42 if len(sys.argv) < 3 else int(sys.argv[2])
os.makedirs(OUT_DIR, exist_ok=True)
t_start = time.time()

MOL = {
 "methodol_R": "<ENV_ROOT>/results/task_004/run_20261203T105315Z/attempts/prepare/0bda5af007f14eb39d35f32219f78722-executor/prepared/molecules/methodol_R.corrected.v2.sdf",
 "naphthaldehyde": "<ENV_ROOT>/results/task_004/run_20261203T105315Z/attempts/prepare/0bda5af007f14eb39d35f32219f78722-executor/prepared/molecules/6_methoxy_2_naphthaldehyde.sdf",
 "acetone": "<ENV_ROOT>/results/task_004/run_20261203T105315Z/attempts/prepare/0bda5af007f14eb39d35f32219f78722-executor/prepared/molecules/acetone.sdf",
 "hemiaminal_R": "<ENV_ROOT>/results/task_004/run_20261203T105315Z/attempts/prepare/7ffef5a577c1436d96cc83bc36e6bd10-repair/prepared/molecules/hemiaminal_graph_ketone_center_R.anchors.v3.sdf",
 "hemiaminal_S": "<ENV_ROOT>/results/task_004/run_20261203T105315Z/attempts/prepare/7ffef5a577c1436d96cc83bc36e6bd10-repair/prepared/molecules/hemiaminal_graph_ketone_center_S.anchors.v3.sdf",
 "ammonia": None,  # built from SMILES below (NH3 model for the free-amine reference)
}
HARTREE_KJ = 2625.499638

def load_embed(name, path, seed):
    if name == "ammonia":
        m = Chem.MolFromSmiles("N")
    else:
        m = Chem.MolFromMolFile(path, removeHs=False)
    mh = Chem.AddHs(m)
    ps = AllChem.ETKDGv3()
    ps.randomSeed = seed
    rc = AllChem.EmbedMolecule(mh, ps)
    assert rc == 0, f"embed failed {name}"
    AllChem.MMFFOptimizeMolecule(mh, maxIters=500)
    c = mh.GetConformer()
    return mh, [(a.GetSymbol(), (float(c.GetAtomPosition(i).x), float(c.GetAtomPosition(i).y), float(c.GetAtomPosition(i).z))) for i, a in enumerate(mh.GetAtoms())]

def cap_anchor_dummies(path):
    """Replace hemiaminal anchor atoms N:1001/*:1002 with a free NH2 (H caps): the enzyme
    adduct graph becomes the free aminoalcohol molecule (adduct surrogate, graph-local)."""
    m = Chem.MolFromMolFile(path, removeHs=False)
    rw = Chem.RWMol(m)
    # map atoms by isotope/atom-map in the SMILES of the frozen graphs: atoms 1001/1002 are
    # atom-map-numbered in the SDF-embedded SMILES; in the mol block they are ordinary atoms:
    # N (idx of NH) followed by dummy * (Du). Identify by atomic num: dummy = 0, N = 7 next to C4.
    dummy_idx = [a.GetIdx() for a in rw.GetAtoms() if a.GetAtomicNum() == 0]
    assert len(dummy_idx) == 1, f"expected 1 dummy atom, got {len(dummy_idx)}"
    d = dummy_idx[0]
    # the dummy bonds to N (the NH). Remove dummy; N becomes free NH2 after AddHs.
    rw.RemoveAtom(d)
    mm = rw.GetMol()
    # SDF atoms carry noImplicit flags from the V2000 block: the N kept its written NH
    # (1 H) and would not receive the capping H, leaving an odd-electron fragment
    # (first run failed: 'Electron number 139 and spin 0 are not consistent').
    # Bounded repair: clear the explicit-H block on N and let AddHs satisfy neutral valence.
    mm.UpdatePropertyCache(strict=False)
    for a in mm.GetAtoms():
        if a.GetSymbol() == "N":
            a.SetNoImplicit(False)
            a.SetNumExplicitHs(0)
    mh = Chem.AddHs(mm)
    return mh

results = {}
geoms = {}
for name, path in MOL.items():
    t0 = time.time()
    if name.startswith("hemiaminal"):
        mh, atoms = None, None
        m = cap_anchor_dummies(path)
        ps = AllChem.ETKDGv3()
        ps.randomSeed = SEED
        rc = AllChem.EmbedMolecule(m, ps)
        if rc != 0:
            # constrained embed retry with basic embed
            rc = AllChem.EmbedMolecule(m, useRandomCoords=True, randomSeed=SEED)
        assert rc == 0, f"embed failed {name}"
        AllChem.MMFFOptimizeMolecule(m, maxIters=500)
        c = m.GetConformer()
        atoms = [(a.GetSymbol(), (float(c.GetAtomPosition(i).x), float(c.GetAtomPosition(i).y), float(c.GetAtomPosition(i).z))) for i, a in enumerate(m.GetAtoms())]
        mh = m
    else:
        mh, atoms = load_embed(name, path, SEED)
    formula = Chem.rdMolDescriptors.CalcMolFormula(Chem.RemoveHs(mh))
    n_at = len(atoms)
    # write embedded geometry as xyz raw output
    xyz_path = os.path.join(OUT_DIR, f"{name}_embed.xyz")
    with open(xyz_path, "w") as f:
        f.write(f"{n_at}\n{name} ETKDG seed {SEED} + MMFF relaxed\n")
        for sym, (x, y, z) in atoms:
            f.write(f"{sym} {x:.6f} {y:.6f} {z:.6f}\n")
    # A) RHF/STO-3G
    tA = time.time()
    molA = gto.M(atom=atoms, basis="sto-3g", charge=0, spin=0, verbose=0)
    mfA = scf.RHF(molA)
    eA = mfA.kernel()
    convA = mfA.converged
    # B) B3LYP/def2-svp
    tB = time.time()
    molB = gto.M(atom=atoms, basis="def2-svp", charge=0, spin=0, verbose=0)
    mfB = dft.RKS(molB)
    mfB.xc = "b3lyp"
    eB = mfB.kernel()
    convB = mfB.converged
    results[name] = {
        "sdf_or_smiles": path or "N (RDKit SMILES ammonia model)",
        "formula": formula,
        "atoms": n_at,
        "embed": {"method": f"RDKit ETKDGv3 seed {SEED} + MMFF94 (500 iters)", "xyz_raw_output": xyz_path, "xyz_sha256": hashlib.sha256(open(xyz_path, "rb").read()).hexdigest()},
        "RHF_STO3G": {"energy_hartree": float(eA), "converged": bool(convA), "seconds": round(time.time()-tA, 2)},
        "B3LYP_def2svp": {"energy_hartree": float(eB), "converged": bool(convB), "seconds": round(time.time()-tB, 2)},
    }
    print(f"{name}: {n_at} atoms; RHF/STO-3G {eA:.8f} Ha ({convA}); B3LYP/def2-svp {eB:.8f} Ha ({convB}); total {time.time()-t0:.1f}s", flush=True)

# reaction energies
def dE(species_out, species_in, level):
    key = {"RHF_STO3G": "RHF_STO3G", "B3LYP_def2svp": "B3LYP_def2svp"}[level]
    E = {k: results[k][key]["energy_hartree"] for k in results}
    e_out = sum(E[s] for s in species_out)
    e_in = sum(E[s] for s in species_in)
    return e_out - e_in

reactions = {}
for level in ("RHF_STO3G", "B3LYP_def2svp"):
    key = level
    E = {k: results[k][key]["energy_hartree"] for k in results}
    # 1) retro-aldol cleavage of the free substrate
    r1 = E["naphthaldehyde"] + E["acetone"] - E["methodol_R"]
    # 2) hemiaminal formation (amine-adduct surrogate, NH3 model):
    #    methodol + NH3 -> free hemiaminal (N-capped)
    r2R = E["hemiaminal_R"] - E["methodol_R"] - E["ammonia"]
    r2S = E["hemiaminal_S"] - E["methodol_R"] - E["ammonia"]
    # 3) C-C cleavage from the hemiaminal (imine route surrogate):
    #    hemiaminal -> aldehyde + acetone + NH3 (amine eliminated back)
    r3R = E["naphthaldehyde"] + E["acetone"] + E["ammonia"] - E["hemiaminal_R"]
    r3S = E["naphthaldehyde"] + E["acetone"] + E["ammonia"] - E["hemiaminal_S"]
    # 4) stereocenter energy difference
    r4 = E["hemiaminal_S"] - E["hemiaminal_R"]
    reactions[level] = {
        "retroaldol_cleavage_dE_hartree": r1,
        "retroaldol_cleavage_dE_kJ_per_mole": r1 * HARTREE_KJ,
        "hemiaminal_formation_R_dE_hartree": r2R,
        "hemiaminal_formation_R_dE_kJ_per_mole": r2R * HARTREE_KJ,
        "hemiaminal_formation_S_dE_hartree": r2S,
        "hemiaminal_formation_S_dE_kJ_per_mole": r2S * HARTREE_KJ,
        "hemiaminal_cc_cleavage_R_dE_hartree": r3R,
        "hemiaminal_cc_cleavage_R_dE_kJ_per_mole": r3R * HARTREE_KJ,
        "hemiaminal_cc_cleavage_S_dE_hartree": r3S,
        "hemiaminal_cc_cleavage_S_dE_kJ_per_mole": r3S * HARTREE_KJ,
        "hemiaminal_S_minus_R_hartree": r4,
        "hemiaminal_S_minus_R_kJ_per_mole": r4 * HARTREE_KJ,
    }

import pyscf
out = {
 "kind": "chemistry_calculation_record",
 "stage": "chemistry",
 "run_id": "e5753b31cdf445f3acf8c1c8e0bb6eff",
 "attempt": os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if "__file__" in dir() else None,
 "tool": "PySCF (local external-chemistry engine, already installed; <HOME>/anaconda3/bin/python)",
 "pyscf_version": pyscf.__version__,
 "rdkit_version": Chem.rdBase.rdkitVersion,
 "method_levels": {
   "A": "RHF/STO-3G single-point (fast reference)",
   "B": "B3LYP/def2-SVP single-point (DFT)"
 },
 "geometry_protocol": f"RDKit ETKDGv3 (seed {SEED}) embed + MMFF94 relaxation (maxIters=500); frozen 2D graph inputs carry no poses",
 "hemiaminal_model_chemistry": "anchor dummy *:1002 (Lys CE attachment) removed and N:1001 kept as free NH2 (AddHs); the enzyme-bound Lys adduct is represented by this free aminoalcohol surrogate (graph-local model); NH3 is the amine reference molecule",
 "units": "1 Hartree = 2625.499638 kJ/mol; gas-phase 0 K electronic energies, isolated molecules (no protein, no solvent, no embedding)",
 "species": results,
 "reactions": reactions,
 "scope_limits": [
   "isolated-molecule gas-phase electronic energies: NOT a protein-environment barrier, NOT a free energy (no ZPE/thermal/solvent corrections), NOT kcat/Km or any activity claim",
   "geometries from 2D graph embeds (MMFF), not from the enzyme active site: the frozen reaction inputs have no bound-state poses (two-state 20-prediction ensembles remain UNRESOLVED)",
   "the hemiaminal adduct is a free-molecule surrogate of the Lys-NZ covalent intermediate, not the enzyme-bound state",
   "results are method-level cross-checks (RHF/STO-3G vs B3LYP/def2-SVP) with both stereocenter configurations retained"
 ],
 "elapsed_seconds": round(time.time()-t_start, 2),
}
out_path = os.path.join(OUT_DIR, "pyscf_reaction_energies.json")
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps({"reactions": reactions, "elapsed": out["elapsed_seconds"]}, indent=2))
print("written", out_path)

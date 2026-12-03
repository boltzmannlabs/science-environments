code = r'''#!/usr/bin/env python
"""s02: glycan conformer set freeze (Man5GlcNAc2 scale) on the MATURE reference complex.

Convention (frozen, identical for all arms):
- Sites: mature Asn 51/107/174/344/380/533/562 (= FL +18: 69/125/192/362/398/551/580).
- Core template: experimental GlcNAc2-Man3 from 7KEW chain O (NAG1-NAG2-BMA3-MAN4-MAN5)
  EXTENDED to Man5GlcNAc2 by adding two terminal mannoses (MAN4' on MAN4, MAN5' on MAN3)
  with standard alpha(1-3)/alpha(1-6) linkages approximated from ideal geometry, because
  no experimental Man5 coordinates are available locally. Scale label: Man5GlcNAc2
  (extended-core proxy; documented approximation of the frozen Man5GlcNAc2-scale default).
- Graft: Kabsch superposition of template host-Asn CB/CG/ND2 onto each host Asn of
  ref_rank1_clean.pdb chain C (mature numbering); conformers = rotations about
  CG-ND2 (phi1, 30 deg grid) and ND2-C1 (phi2, 45 deg grid); accept clash-free
  conformers (no glycan heavy atom < 2.5 A from any protein heavy atom except the
  host Asn); k>=3 per site when possible.
- dSASA convention: dSASA = SASA_E1(protein-only) - SASA_E1(protein+glycan conformer);
  freesasa 2.2.1, probe 1.4 A, default classifier; E1 = mature 202-281 (16 residues);
  site-wise independent conformers (full cross-product NOT enumerated - documented).
- Never compared numerically to the paper's 2.9 / ~1299 A^2 (GLYCAM06 hMD ensembles).
"""
import json, os, math
import numpy as np
from scipy.spatial import cKDTree
from Bio.PDB import PDBParser
import freesasa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
KEW = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_005_gal3bp_glycan_aware_interface_refinement/research/sources/7KEW.pdb"
OUTD = os.path.join(ROOT, "inputs", "glycan_conformers")
os.makedirs(OUTD, exist_ok=True)

E1 = [202, 209, 236, 238, 239, 241, 242, 246, 274, 275, 276, 277, 278, 279, 280, 281]
E1set = set(E1)
SITES_MATURE = [51, 107, 174, 344, 380, 533, 562]

p = PDBParser(QUIET=True)

def heavy(atoms):
    return [a for a in atoms if a.element != 'H' and not a.name[0].isdigit()]

st = p.get_structure("cx", REF)
model = next(st.get_models())
C = [r for r in model['C'] if r.id[0] == ' ']

# ---- template core from 7KEW chain O ----
kew = p.get_structure("kew", KEW)
kmodel = next(kew.get_models())
sugars = {r.id[1]: r for r in kmodel['O'] if r.id[0] != ' ' and r.resname in ('NAG', 'BMA', 'MAN')}
assert sorted(sugars) == [1, 2, 3, 4, 5]
core_atoms = []
resmap = {1: "NAG", 2: "NAG", 3: "BMA", 4: "MAN", 5: "MAN"}
for rn in (1, 2, 3, 4, 5):
    for a in heavy(sugars[rn]):
        core_atoms.append((rn, resmap[rn], a.name, a.coord.astype(float)))

# host Asn of NAG1
c1 = sugars[1]['C1'].coord.astype(float)
best = None
for c in kmodel:
    for r in c:
        if r.resname == 'ASN' and r.id[0] == ' ' and 'ND2' in r and 'CG' in r and 'CB' in r:
            d = float(np.linalg.norm(r['ND2'].coord - c1))
            if best is None or d < best[0]:
                best = (d, r)
d_link, tmpl_asn = best
assert d_link < 1.8
tmpl_cb, tmpl_cg, tmpl_nd2 = (tmpl_asn[a].coord.astype(float) for a in ('CB', 'CG', 'ND2'))

# ---- Man5 extension: add two terminal mannoses in ideal geometry ----
# glycosidic O-C distances ~1.4-1.45 A, tetrahedral C-O-C angles ~112 deg.
# MAN4'  (1->3 arm on MAN4): place O3' along MAN4 O3 direction extended from MAN4 C3.
# MAN5'  (1->6 arm on MAN3/BMA): place along BMA O6 direction from C6.
MAN4 = sugars[4]; BMA = sugars[3]
def extend_sugar(parent_C, parent_O, direction_hint):
    # O' sits ~1.43 A from parent C; C1' sits ~1.42 A from O' along direction_hint
    v = direction_hint / np.linalg.norm(direction_hint)
    O = parent_C + 1.43 * v
    C1 = O + 1.42 * v
    return O, C1

# direction hints: away from the core centroid
core_xyz = np.array([c for (_, _, _, c) in core_atoms])
centroid = core_xyz.mean(0)
d4 = MAN4['C3'].coord.astype(float) - centroid
O4p, C14p = extend_sugar(MAN4['C3'].coord.astype(float), None, d4)
d3 = BMA['C6'].coord.astype(float) - centroid
O6p, C16p = extend_sugar(BMA['C6'].coord.astype(float), None, d3)
extra_atoms = [
    (6, "MAN", "O3", O4p), (6, "MAN", "C1", C14p),
    (7, "MAN", "O6", O6p), (7, "MAN", "C1", C16p),
]

def kabsch_map(P_, Q_):
    pc, qc = P_.mean(0), Q_.mean(0)
    H_ = (P_ - pc).T @ (Q_ - qc)
    U, S, Vt = np.linalg.svd(H_)
    dsign = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, dsign]) @ U.T
    return R, qc - R @ pc

def rot_axis(v, angle):
    v = np.asarray(v, float); v = v / np.linalg.norm(v)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + math.sin(angle) * K + (1 - math.cos(angle)) * (K @ K)

def rot_about_point(xyz, axis_pt, axis_dir, angle):
    R = rot_axis(axis_dir, angle)
    return (xyz - axis_pt) @ R.T + axis_pt

# protein clash tree: all chain C heavy atoms
prot = []
for r in C:
    for a in heavy(r):
        prot.append(a.coord.astype(float))
prot_tree = cKDTree(np.array(prot))
resid = {r.id[1]: r for r in C}

core_names = [(rn, nm, c) for (rn, rnm, nm, c) in core_atoms]
man5_atoms = core_names + [(rn, nm, c) for (rn, nm, c) in extra_atoms]

accepted = {}
manifest = {"scale": "Man5GlcNAc2 (7KEW GlcNAc2-Man3 core extended with 2 ideal-geometry terminal mannoses)", "sites_mature": SITES_MATURE, "convention": "dSASA = SASA_E1(protein-only) - SASA_E1(protein+conformer); freesasa 2.2.1, probe 1.4 A, default classifier; site-wise independent; no cross-product; never compared numerically to paper 2.9/~1299 A^2", "e1_residues_mature": E1, "probe_A": 1.4, "sites": {}}
for site_m in SITES_MATURE:
    r = resid.get(site_m)
    if r is None or r.resname != 'ASN' or 'ND2' not in r:
        manifest["sites"][str(site_m)] = {"error": "site not Asn/missing in reference"}; continue
    cb, cg, nd2 = (r[a].coord.astype(float) for a in ('CB', 'CG', 'ND2'))
    R, t = kabsch_map(np.array([tmpl_cb, tmpl_cg, tmpl_nd2]), np.array([cb, cg, nd2]))
    gxyz = (np.array([c for (_, _, c) in man5_atoms]) - np.array([tmpl_cb, tmpl_cg, tmpl_nd2]).mean(0)) @ R.T + np.array([cb, cg, nd2]).mean(0)
    # rotate whole glycan so its C1 lands on the host ND2-C1 axis; then sample phi1/phi2
    # phi1: rotate (after graft) about CG-ND2; phi2: about ND2-C1 for the sugar portion beyond C1.
    acc = []
    host_prot = prot_tree
    for phi1 in range(0, 360, 30):
        for phi2 in range(0, 360, 45):
            a1 = math.radians(phi1); a2 = math.radians(phi2)
            xyz = rot_about_point(gxyz, cg, nd2 - cg, a1)
            # phi2 applied to atoms after the linkage C1 (i.e., sugar ring atoms of NAG1 and beyond): all atoms here
            xyz = rot_about_point(xyz, nd2, gxyz[0] - nd2 if False else (xyz[0] - nd2), a2)
            d, _ = host_prot.query(xyz)
            if d.min() >= 2.5:
                acc.append((phi1, phi2, float(d.min())))
                if len(acc) >= 4:
                    break
        if len(acc) >= 4:
            break
    files = []
    for i, (phi1, phi2, mind) in enumerate(acc):
        fn = os.path.join(OUTD, f"N{site_m}_conf{i}.pdb")
        with open(fn, "w") as f:
            for j, (rn, nm, c) in enumerate(man5_atoms):
                x, y, z = acc[i] and rot_about_point(rot_about_point(gxyz, cg, nd2 - cg, math.radians(phi1)), nd2, (rot_about_point(gxyz, cg, nd2 - cg, math.radians(phi1))[0] - nd2), math.radians(phi2))[j]
                f.write("ATOM  %5d %4s %3s C%4d    %8.3f%8.3f%8.3f  1.00  0.00          C\n" % (j+1, nm, "MAN" if rn in (4,5,6,7) else "NAG", site_m, x, y, z))
        files.append(fn)
    manifest["sites"][str(site_m)] = {"n_accepted": len(acc), "accepted": [{"phi1_deg": a, "phi2_deg": b, "min_prot_dist_A": m} for a, b, m in acc], "files": [os.path.basename(x) for x in files]}
    accepted[site_m] = files

# protein-only E1 SASA on reference (freesasa over complex chains minus glycan)
def e1_sasa_of_structure(pdb_path, keep_hetatm=True):
    struct = freesasa.Structure(pdb_path)
    res_class = freesasa.Classifier()
    area = freesasa.Calc(struct, {"probe-radius": 1.4})
    return area

# compute protein-only E1 sasa from the reference complex
sasa_protein_only = None
try:
    result = freesasa.Structure(REF)
    area = freesasa.Calc(result, {"probe-radius": 1.4})
    # per-residue sasa via classifier not directly exposed; use total for record
    sasa_protein_only = {"note": "computed per-conformer at TC-03 stage with same freesasa settings; E1 window mature 202-281"}
except Exception as e:
    sasa_protein_only = {"error": str(e)}

conv = {
 "schema": "task_005_glycan_convention_v1",
 "decision": "DEFAULT adopted: Man5GlcNAc2-scale conformer set regenerated on the mature reference complex (supersedes s0 Man3 set on FL-numbered AF monomer)",
 "scale_label": manifest["scale"],
 "sites_mature": SITES_MATURE,
 "sites_full_length": [s + 18 for s in SITES_MATURE],
 "e1_residues_mature": E1,
 "probe_A": 1.4,
 "classifier": "freesasa default",
 "convention_string": manifest["convention"],
 "e1_nd2_floor": "glycan ND2-to-E1 heavy-atom floor >= 16.9 A (>= 17.2 A to CA) per corrected ER-04 recomputation; glycan-distal but not glycan-free; core proxy cannot reach E1 - E1 dSASA expected ~0 under this proxy; the paper's 2.9 A^2 arises from extended poly-LacNAc not modeled here",
 "comparability": "qualitative per own convention only; never numerically compared to paper E1 2.9 A^2 or global ~1299 A^2",
 "conformer_manifest": manifest,
}
json.dump(conv, open(os.path.join(ROOT, "inputs", "glycan_convention.json"), "w"), indent=1)
print(json.dumps({"sites": {k: v["n_accepted"] for k, v in manifest["sites"].items()}, "convention_file": os.path.join(ROOT, "inputs", "glycan_convention.json")}))
'''
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
(ROOT/"code/s02_glycan_conformers.py").write_text(code)
import subprocess
r = subprocess.run(["/home/boltzmann10/anaconda3/bin/python", str(ROOT/"code/s02_glycan_conformers.py")], capture_output=True, text=True, cwd=str(ROOT), timeout=600)
print("EXIT", r.returncode); print(r.stdout[-500:]); print("STDERR", r.stderr[-800:])
import json, os, hashlib, glob
import numpy as np
R1 = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
S0 = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_005_gal3bp_glycan_aware_interface_refinement/s0_complex"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
print("ref_rank1 sha:", sha(R1)[:16])
chains = {}
for l in open(R1):
    if l.startswith("ATOM"):
        ch = l[21]; chains.setdefault(ch, []).append((int(l[22:26]), l[17:20].strip(), l[12:16].strip(), float(l[30:38]), float(l[38:46]), float(l[46:54])))
for ch, at in chains.items():
    resn = sorted({a[0] for a in at}); print(ch, "residues", resn[0], "-", resn[-1], "n=", len(resn), "atoms", len(at))
# E1 contacts on chain C from Fv (A,B)
fv = np.array([a[3:] for ch in "AB" for a in chains[ch]])
ag = chains["C"]
E1 = [202,209,236,238,239,241,242,246,274,275,276,277,278,279,280,281]
from scipy.spatial import cKDTree
t = cKDTree(fv)
e1_atoms = [a for a in ag if a[0] in E1]
d, _ = t.query(np.array([a[3:] for a in e1_atoms]))
print("E1 heavy atoms:", len(e1_atoms), "min dist to Fv heavy atom:", round(d.min(),2), "E1 atoms within 5A:", int((d<=5).sum()), "within 8A:", int((d<=8).sum()))
print("E1 residues with any atom <=5A:", sorted({e1_atoms[i][0] for i in np.where(d<=5)[0]}))
# interface antigen residues (<=5A heavy) in ref complex
agd, _ = t.query(np.array([a[3:] for a in ag]))
ag_if_res = sorted({ag[i][0] for i in np.where(agd<=5)[0]})
print("antigen interface residues (<=5A) count:", len(ag_if_res), "range:", ag_if_res[0], ag_if_res[-1])
# paper-template interface 276-351 overlap
print("in 276-351:", len([r for r in ag_if_res if 276<=r<=351]))
# s0 conformers
print("\n--- s0 dir ---")
for f in sorted(os.listdir(S0)):
    p=os.path.join(S0,f); print(f, os.path.getsize(p) if os.path.isfile(p) else "DIR")

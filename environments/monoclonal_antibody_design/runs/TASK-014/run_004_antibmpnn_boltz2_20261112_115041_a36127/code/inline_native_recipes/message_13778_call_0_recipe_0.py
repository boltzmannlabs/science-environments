import json, os
import numpy as np

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
DEST = f"{ROOT}/boltz2_structures"

AA3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
REF_VH = "EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRGGPYYYYGMDVWGQGTTVTVSSASTKGPSVFPLAPGTAALGCLVKDYFPEPVTVSWNSGALTSGVHTFPAVLQSSGLYSLSSVVTVPSSSLGTQTYICNVNHKPSNTKVDKKVEPK"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIKRTVAAPSVFIFPPSDEQLKSGTASVVCLLNNFYSREAKVQWKVDNALQSGNSQESVTEQDSKDSTYSLSSTLTLSKADYEKHKVYACEVTHQGLSSPVTKSFNRGE"

def parse_chain(pdb, chain_id):
    seq, xyz = [], []
    seen = set()
    for line in open(pdb):
        if not (line.startswith("ATOM") or line.startswith("HETATM")):
            continue
        if line[21:22] != chain_id:
            continue
        resi = line[22:27].strip()
        if line[12:16].strip() != "CA":
            continue
        if resi in seen:
            continue
        seen.add(resi)
        seq.append(AA3.get(line[17:20].strip(), "X"))
        xyz.append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
    return "".join(seq), np.array(xyz)

def kabsch(P, Q):
    Pc = P - P.mean(0); Qc = Q - Q.mean(0)
    U, S, Vt = np.linalg.svd(Pc.T @ Qc)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    return R, P.mean(0), Q.mean(0)

def superimposed_rmsd(ref_X, cand_X, fit_mask, measure_idx):
    R, cP, cQ = kabsch(cand_X[fit_mask], ref_X[fit_mask])
    cand_fit = ((R @ (cand_X - cP).T).T) + cQ
    diff2 = ((cand_fit[measure_idx] - ref_X[measure_idx]) ** 2).sum(1)
    return float(np.sqrt(diff2.mean()))

ref_pdb = f"{DEST}/reference/boltz_pdb/1_model_0.pdb"
vh_seq, vh_xyz = parse_chain(ref_pdb, "A")
vl_seq, vl_xyz = parse_chain(ref_pdb, "B")
assert vh_seq == REF_VH, f"VH: {vh_seq[:40]}..."
assert vl_seq == REF_VL, f"VL: {vl_seq[:40]}..."
print("reference sequences verified")

n_vh, n_vl = len(vh_seq), len(vl_seq)
CDRS = {"hcdr1": (25, 32), "hcdr2": (50, 57), "hcdr3": (96, 108)}
cdr_mask = np.zeros(n_vh, bool)
for s, e in CDRS.values():
    cdr_mask[s:e+1] = True

ref_fv = np.vstack([vh_xyz, vl_xyz])
fw_fit_mask = np.concatenate([~cdr_mask, np.ones(n_vl, bool)])
regions = {
    "hcdr1": np.arange(25, 33),
    "hcdr2": np.arange(50, 58),
    "hcdr3": np.arange(96, 109),
    "hcdr123": np.where(cdr_mask)[0],
    "fv": np.arange(n_vh + n_vl),
}

jobs = json.load(open(f"{ROOT}/boltz2_scrmsd_jobs.json"))
results = {}
for j in jobs:
    name = j["id"]
    if name == "task014_hcdr3_004":
        continue
    pdb = f"{DEST}/{name}/boltz_pdb/1_model_0.pdb"
    vh_s, vh_x = parse_chain(pdb, "A")
    vl_s, vl_x = parse_chain(pdb, "B")
    assert vh_s == j["vh"] and vl_s == j["vl"], f"{name} seq mismatch"
    cand_fv = np.vstack([vh_x, vl_x])
    results[name] = {r: round(superimposed_rmsd(ref_fv, cand_fv, fw_fit_mask, idx), 4)
                     for r, idx in regions.items()}

for name, row in results.items():
    print(f"{name:22s} " + "  ".join(f"{k}={v:6.3f}" for k, v in row.items()))

json.dump(results, open(f"{DEST}/scrmsd_results.json", "w"), indent=1)
print(f"\n{len(results)} candidates measured (task014_hcdr3_004 pending replacement job)")
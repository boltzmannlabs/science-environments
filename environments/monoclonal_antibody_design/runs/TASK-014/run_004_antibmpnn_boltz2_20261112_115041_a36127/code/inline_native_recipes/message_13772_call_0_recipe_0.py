import json, os
import numpy as np

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
DEST = f"{ROOT}/boltz2_structures"

three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def parse_chain(pdb, chain_id):
    seq, xyz = [], []
    seen = set()
    for line in open(pdb):
        if not (line.startswith("ATOM") or line.startswith("HETATM")):
            continue
        if line[21:22] != chain_id:
            continue
        atom = line[12:16].strip()
        resi = line[22:27].strip()
        if atom != "CA":
            continue
        key = (resi, atom)
        if key in seen:
            continue
        seen.add(key)
        seq.append(three2one.get(line[17:20].strip(), "X"))
        xyz.append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
    return "".join(seq), np.array(xyz)

def kabsch(P, Q):
    Pc = P - P.mean(0); Qc = Q - Q.mean(0)
    H = Pc.T @ Qc
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    return R, P.mean(0), Q.mean(0)

def rmsd(P, Q):
    return float(np.sqrt(((P - Q) ** 2).sum(1).mean()))

def superimposed_rmsd(ref_X, cand_X, fit_mask, measure_mask):
    """Fit on fit_mask, RMSD on measure_mask (no refit)."""
    R, cP, cQ = kabsch(cand_X[fit_mask], ref_X[fit_mask])
    cand_fit = ((R @ (cand_X - cP).T).T) + cQ
    return rmsd(ref_X[measure_mask], cand_fit[measure_mask])

# ---- reference: chain A is VH (214, ends WGQGTTVTVSS...), chain B is VL ----
ref_pdb = f"{DEST}/reference/boltz_pdb/1_model_0.pdb"
ref_vh_seq, ref_vh_xyz = parse_chain(ref_pdb, "A")
ref_vl_seq, ref_vl_xyz = parse_chain(ref_pdb, "B")
assert len(ref_vh_seq) == 214 and len(ref_vl_seq) == 213
assert ref_vh_seq == "EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRGGPYYYYGMDVWGQGTTVTVSSASTKGPSVFPLAPGTAALGCLVKDYFPEPVTVSWNSGALTSGVHTFPAVLQSSGLYSLSSVVTVPSSSLGTQTYICNVNHKPSNTKVDKKVEPK", "VH seq mismatch!"
assert ref_vl_seq == "DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIKRTVAAPSVFIFPPSDEQLKSGTASVVCLLNNFYSREAKVQWKVDNALQSGNSQESVTEQDSKDSTYSLSSTLTLSKADYEKHKVYACEVTHQGLSSPVTKSFNRGE", "VL seq mismatch!"
print("reference VH/VL sequences verified against input sequences")

# CDR positions (zero-based, inclusive) — from IgDesign region definitions
CDRS = {"hcdr1": (25, 32), "hcdr2": (50, 57), "hcdr3": (96, 108)}
n_vh = len(ref_vh_seq)
cdr_mask = np.zeros(n_vh, bool)
for s, e in CDRS.values():
    cdr_mask[s:e+1] = True
fw_mask = ~cdr_mask
print(f"VH {n_vh} residues; CDR positions {cdr_mask.sum()}, framework {fw_mask.sum()}")

# Fv = VH+VL combined coordinates
def fv_coords(vh_xyz, vl_xyz):
    return np.vstack([vh_xyz, vl_xyz])

ref_fv = fv_coords(ref_vh_xyz, ref_vl_xyz)
n_vl = len(ref_vl_seq)

# For candidates: same layout. Fit masks in Fv index space:
# VH framework = [0..214), VL framework = [214..214+213)
fw_fit_mask = np.concatenate([fw_mask, np.ones(n_vl, bool)])
cdr1_fv = slice(25, 33); cdr2_fv = slice(50, 58); cdr3_fv = slice(96, 109)
cdr123_fv = np.concatenate([np.zeros(n_vh, bool), np.zeros(n_vl, bool)])
cdr123_fv[cdr_mask] = True

regions = {
    "hcdr1": np.arange(25, 33),
    "hcdr2": np.arange(50, 58),
    "hcdr3": np.arange(96, 109),
    "hcdr123": np.where(cdr_mask)[0],
    "fv": np.arange(len(ref_fv)),
}

# Load candidates
jobs = json.load(open(f"{ROOT}/boltz2_scrmsd_jobs.json"))
results = {}
for j in jobs:
    name = j["id"]
    if name == "task014_hcdr3_004":
        continue  # replacement job pending
    pdb = f"{DEST}/{name}/boltz_pdb/1_model_0.pdb"
    vh_seq, vh_xyz = parse_chain(pdb, "A")
    vl_seq, vl_xyz = parse_chain(pdb, "B")
    assert vh_seq == j["vh"] and vl_seq == j["vl"], f"{name}: sequence mismatch in predicted structure!"
    cand_fv = fv_coords(vh_xyz, vl_xyz)
    row = {}
    for rname, idx in regions.items():
        row[rname] = round(superimposed_rmsd(ref_fv, cand_fv, fw_fit_mask, idx), 4)
    results[name] = row
    print(f"{name}: " + "  ".join(f"{k}={v}" for k, v in row.items()))

json.dump(results, open(f"{DEST}/scrmsd_results.json", "w"), indent=1)
print(f"\n{len(results)} candidates measured")
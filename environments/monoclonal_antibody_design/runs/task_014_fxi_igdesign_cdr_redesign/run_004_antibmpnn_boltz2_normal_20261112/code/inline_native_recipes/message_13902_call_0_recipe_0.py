import json, os, urllib.request, zipfile, io
import numpy as np

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
HEADERS = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
DEST = f"{ROOT}/boltz2_structures"

# 1) download replacement
body = json.dumps({"docId": "6af6bfe4151859e2f5a9efea", "job_name": "Boltz2"}).encode()
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET", headers=HEADERS)
with urllib.request.urlopen(req, timeout=90) as r:
    res = json.load(r)
dl = res["OutputData"]["pdb_zip"]["download_link"]
link = dl[0] if isinstance(dl, list) else dl
with urllib.request.urlopen(link, timeout=180) as r:
    zbytes = r.read()
zf = zipfile.ZipFile(io.BytesIO(zbytes))
target = f"{DEST}/task014_hcdr3_004"
zf.extractall(target)
print("downloaded:", zf.namelist())

# update registry
reg = json.load(open(f"{ROOT}/boltz2_doc_ids.json"))
reg["task014_hcdr3_004"] = "6af6bfe4151859e2f5a9efea"  # replacement doc
json.dump(reg, open(f"{ROOT}/boltz2_doc_ids.json", "w"), indent=2)

# 2) scRMSD for it (same method)
AA3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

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
    return Vt.T @ np.diag([1, 1, d]) @ U.T, P.mean(0), Q.mean(0)

def superimposed_rmsd(ref_X, cand_X, fit_mask, measure_idx):
    R, cP, cQ = kabsch(cand_X[fit_mask], ref_X[fit_mask])
    cand_fit = ((R @ (cand_X - cP).T).T) + cQ
    return float(np.sqrt(((cand_fit[measure_idx] - ref_X[measure_idx]) ** 2).sum(1).mean()))

jobs = {j["id"]: j for j in json.load(open(f"{ROOT}/boltz2_scrmsd_jobs.json"))}
ref_pdb = f"{DEST}/reference/boltz_pdb/1_model_0.pdb"
vh_seq, vh_xyz = parse_chain(ref_pdb, "A")
vl_seq, vl_xyz = parse_chain(ref_pdb, "B")
n_vh, n_vl = len(vh_seq), len(vl_seq)
CDRS = {"hcdr1": (25, 32), "hcdr2": (50, 57), "hcdr3": (96, 108)}
cdr_mask = np.zeros(n_vh, bool)
for s, e in CDRS.values():
    cdr_mask[s:e+1] = True
ref_fv = np.vstack([vh_xyz, vl_xyz])
fw_fit_mask = np.concatenate([~cdr_mask, np.ones(n_vl, bool)])
regions = {"hcdr1": np.arange(25, 33), "hcdr2": np.arange(50, 58),
           "hcdr3": np.arange(96, 109), "hcdr123": np.where(cdr_mask)[0],
           "fv": np.arange(n_vh + n_vl)}

pdb = f"{target}/boltz_pdb/1_model_0.pdb"
vh_s, vh_x = parse_chain(pdb, "A")
vl_s, vl_x = parse_chain(pdb, "B")
j = jobs["task014_hcdr3_004"]
assert vh_s == j["vh"] and vl_s == j["vl"], "replacement seq mismatch"
cand_fv = np.vstack([vh_x, vl_x])
row = {r: round(superimposed_rmsd(ref_fv, cand_fv, fw_fit_mask, idx), 4) for r, idx in regions.items()}
print("task014_hcdr3_004", row)

results = json.load(open(f"{DEST}/scrmsd_results.json"))
results["task014_hcdr3_004"] = row
json.dump(results, open(f"{DEST}/scrmsd_results.json", "w"), indent=1)
print(f"\nAll {len(results)} entries (incl. reference sanity row):", len(results) - 1, "candidates")
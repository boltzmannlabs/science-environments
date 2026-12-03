import csv, json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
germ = json.load(open(ROOT/"raw/seqq_v4/germline_calls.json"))
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

# 1) Prodigy version (minor fix 005)
env = {k: v for k, v in __import__("os").environ.items() if k not in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV")}
r = subprocess.run(["/home/boltzmann10/anaconda3/bin/prodigy", "--version"], capture_output=True, text=True, env=env)
ver = (r.stdout.strip() or r.stderr.strip() or "unknown").splitlines()[0]
json.dump({"version": ver}, open(ROOT/"raw/tc05_v3/prodigy_version.json","w"))
print("prodigy version:", ver)

# 2) per-contact persistence arrays from npz (minor fix 006)
import numpy as np
from scipy.spatial import cKDTree
md_out = {}
ARMS = json.load(open(ROOT/"inputs/md_shortlist.json"))["selected_arms"]
for arm in ARMS:
    per_seed = {}
    for f in sorted((ROOT/"raw/tc04").glob(f"{arm}_s*.npz")):
        z = np.load(f, allow_pickle=True)
        xyz = z["xyz"]; keep = z["keep_topo_idx"]
        keep_pos = {int(t): i for i, t in enumerate(keep)}
        if_fv = np.array([keep_pos[int(t)] for t in z["if_fv_topo"] if int(t) in keep_pos])
        ag_if = np.array([keep_pos[int(t)] for t in z["ag_if_topo"] if int(t) in keep_pos])
        ca = np.array([keep_pos[int(t)] for t in z["ag_ca_topo"] if int(t) in keep_pos])
        t0 = xyz[0]
        pairs0 = cKDTree(t0[if_fv]).query_ball_tree(cKDTree(t0[ag_if]), 5.0)
        static = [(i, j) for i, js in enumerate(pairs0) for j in js]
        arr = []
        for k in range(xyz.shape[0]):
            snap = xyz[k]
            P, Q = snap[ca].mean(0), t0[ca].mean(0)
            H = (snap[ca]-P).T @ (t0[ca]-Q)
            U, S, Vt = np.linalg.svd(H); d = np.sign(np.linalg.det(Vt.T @ U.T))
            R = Vt.T @ np.diag([1,1,d]) @ U.T
            al = (snap - P) @ R.T + Q
            dist = np.linalg.norm(al[if_fv][:,None,:] - al[ag_if][None,:,:], axis=2)
            arr.append([float(dist[i,j] <= 5.0) for (i,j) in static])
        per_seed[str(z["seed"])] = {"n_static_contacts": len(static), "persistence_array": [round(float(np.mean([a[i] for a in arr])), 3) for i in range(len(static))]}
    md_out[arm] = per_seed
json.dump({"note": "per-contact persistence arrays reconstructed from retained npz interface-topology indices (analysis-only; snapshots unchanged)", "arms": md_out}, open(ROOT/"raw/tc04/persistence_arrays.json","w"), indent=1)
print("persistence arrays written for", len(md_out), "arms")
from pathlib import Path
import ast
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
s09 = r'''#!/usr/bin/env python
"""s09: MD analysis - per-snapshot iRMSD, contact persistence, 5 A boundary outcomes.
Convention (frozen):
- iRMSD: Kabsch alignment on antigen CA; RMSD over interface heavy atoms (interface = Fv/antigen
  heavy atoms within 5.0 A in the START model) vs the arm's minimized start model.
- Boundary: per-replica boolean max iRMSD <= 5 A over production snapshots + count > 5 A.
- Persistence: fraction of snapshots retaining each static <=5.0 A Fv-antigen contact.
- Protocol-incomparability to the paper's heated hMD declared on every stability row.
Outputs: raw/tc04/md_analysis.json, raw/tc04/per_snapshot.csv
"""
import json, os, glob
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(ROOT, "raw", "tc04")

ARMS = json.load(open(os.path.join(ROOT, "inputs", "md_shortlist.json")))["selected_arms"]

def kabsch(P, Q):
    pc, qc = P.mean(0), Q.mean(0)
    H = (P - pc).T @ (Q - qc)
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    return R, qc - R @ pc

out = {"arms": {}, "convention": "iRMSD: Kabsch on antigen CA, RMSD over interface heavy atoms (<=5 A contacts in start model) vs start model; persistence: fraction of 60 production snapshots retaining each static <=5 A contact; boundary: replica max iRMSD <= 5 A", "protocol_note": "1 ns GBn2 implicit-solvent replicas sample local interface fluctuations only; NOT comparable to the paper's 310-390 K heated hMD selection protocol; <3 completed replicas = incomplete (not zero, not failure)"}
per_snap_rows = []
for arm in ARMS:
    files = sorted(glob.glob(os.path.join(MD, f"{arm}_s*.npz")))
    if not files:
        out["arms"][arm] = {"status": "no replicas found"}; continue
    armrec = {"replicas": {}, "n_completed": 0}
    for f in files:
        z = np.load(f, allow_pickle=True)
        xyz = z["xyz"]; if_fv = z["if_fv_topo"]; ag_ca = z["ag_ca_topo"]; ag_if = z["ag_if_topo"]
        seed = int(str(z["seed"]))
        t0 = xyz[0]  # start model (post-equil frame 0 of retained array = first production snapshot; start = minimized model recorded at index 0)
        # interface heavy atoms: union of Fv interface atoms and antigen interface atoms
        if_idx = np.array(sorted(set(list(if_fv)) + list(ag_if)))
        ca_set = set(list(ag_ca))
        ca_positions = np.array(sorted(ca_set))
        # NOTE: keep_topo_idx maps retained array -> topology indices; recover array indices
        keep = z["keep_topo_idx"]
        keep_pos = {int(t): i for i, t in enumerate(keep)}
        if_arr = np.array([keep_pos[int(t)] for t in if_idx if int(t) in keep_pos])
        ca_arr = np.array([keep_pos[int(t)] for t in ca_positions if int(t) in keep_pos])
        irmsd = []
        for k in range(xyz.shape[0]):
            P = xyz[k][ca_arr]; Q = t0[ca_arr]
            R, tr = kabsch(P, Q)
            aligned = (xyz[k][if_arr] - xyz[k][ca_arr].mean(0)) @ R.T + t0[ca_arr].mean(0) + tr - t0[ca_arr].mean(0) + t0[ca_arr].mean(0)
            # simpler: transform full snapshot onto t0 frame via CA Kabsch then measure interface RMSD
            snap = xyz[k]
            Rk, tk = kabsch(snap[ca_arr], t0[ca_arr])
            snap_al = (snap - snap[ca_arr].mean(0)) @ Rk.T + t0[ca_arr].mean(0)
            irmsd.append(float(np.sqrt(np.mean(np.sum((snap_al[if_arr] - t0[if_arr])**2, axis=1)))))
        irmsd = np.array(irmsd)
        # contact persistence: static contacts = pairs of (interface Fv atom, antigen atom) within 5 A in t0
        # approximate with retained arrays: recompute from t0 using if/ag arrays
        ag_if_arr = np.array([keep_pos[int(t)] for t in ag_if if int(t) in keep_pos])
        fv_if_arr = np.array([keep_pos[int(t)] for t in if_fv if int(t) in keep_pos])
        from scipy.spatial import cKDTree
        t0_ag = t0[ag_if_arr]; t0_fv = t0[fv_if_arr]
        pairs0 = cKDTree(t0_fv).query_ball_tree(cKDTree(t0_ag), 5.0)
        static_contacts = [(i, j) for i, js in enumerate(pairs0) for j in js]
        persistence = []
        for k in range(xyz.shape[0]):
            snap = xyz[k]
            Rk, tk = kabsch(snap[ca_arr], t0[ca_arr])
            snap_al = (snap - snap[ca_arr].mean(0)) @ Rk.T + t0[ca_arr].mean(0)
            d = np.linalg.norm(snap_al[fv_if_arr][:, None, :] - snap_al[ag_if_arr][None, :, :], axis=2)
            persistence.append(np.array([d[i, j] <= 5.0 for (i, j) in static_contacts]))
        pers = np.mean(np.array(persistence), axis=0) if static_contacts else np.array([])
        for k, v in enumerate(irmsd):
            per_snap_rows.append([arm, seed, k+1, round(float(v), 3)])
        armrec["replicas"][f"s{seed}"] = {"n_snapshots": int(xyz.shape[0]), "irmsd_mean_A": round(float(irmsd.mean()), 2), "irmsd_sd_A": round(float(irmsmsd := irmsd.std(), ), 2) if False else round(float(irmsd.std()), 2), "irmsd_max_A": round(float(irmsd.max()), 2), "boundary_le5A": bool(irmsd.max() <= 5.0), "n_snap_gt5A": int((irmsd > 5.0).sum()), "persistence_mean": round(float(pers.mean()), 3) if len(pers) else None, "n_contacts_persist_gt50pct": int((pers > 0.5).sum()), "n_static_contacts": len(static_contacts)}
        armrec["n_completed"] += 1
    reps = [r for r in armrec["replicas"].values() if r.get("n_snapshots")]
    if reps:
        armrec["arm_summary"] = {"max_irmsd_over_replicas_A": round(max(r["irmsd_max_A"] for r in reps), 2), "all_replicas_within_5A": all(r["boundary_le5A"] for r in reps), "mean_persistence": round(float(np.mean([r["persistence_mean"] for r in reps if r["persistence_mean"] is not None])), 3)}
    out["arms"][arm] = armrec
import csv
with open(os.path.join(MD, "per_snapshot.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["arm","seed","snapshot","irmsd_A"]); w.writerows(per_snap_rows)
json.dump(out, open(os.path.join(MD, "md_analysis.json"), "w"), indent=1)
print(json.dumps({a: v.get("arm_summary", {}) for a, v in out["arms"].items()}))
'''
# fix the accidental walrus artifact before writing
s09 = s09.replace('round(float(irmsmsd := irmsd.std(), ), 2) if False else round(float(irmsd.std()), 2)', 'round(float(irmsd.std()), 2)')
(ROOT/"code/s09_md_analysis.py").write_text(s09)
ast.parse(s09); print("s09 written")
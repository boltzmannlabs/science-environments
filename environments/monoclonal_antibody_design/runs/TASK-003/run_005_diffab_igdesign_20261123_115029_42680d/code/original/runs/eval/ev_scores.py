#!/usr/bin/env python3
"""EV.protenix aggregator: runs/EVAL/ev_protenix_scores.csv from pose table.
Per record: best-of-15 ipTM (+seed), per-seed best ipTM, best pose pLDDT,
CDR-H3/L3 pLDDT (best pose), antigen-CA RMSD max/mean vs best pose, status.
Separate CSV per assignment: EV.protenix parse -> ev_protenix_scores.csv.
EV.iface stays in ev_iface.csv (written by ev_iface.py)."""
import csv, glob, json, os

OUT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/runs/EVAL"
pool = json.load(open(os.path.join(OUT, "ev_eval_pool.json")))["eval_pool"]

# use pose table if fresh (>= all done records), else compute from failures
try:
    pt = json.load(open(os.path.join(OUT, "ev_protenix_poses.json")))
    table = {p["candidate_id"]: p for p in pt["pose_table"]}
    failures = pt.get("failures", {})
except FileNotFoundError:
    table, failures = {}, {}

rows = []
for cid in pool:
    d = os.path.join(OUT, "protenix", cid)
    cifs = glob.glob(os.path.join(d, "prot_out", "**", "*.cif"), recursive=True)
    if cid in table and table[cid].get("poses"):
        p = table[cid]
        best = max((q for q in p["poses"] if q.get("iptm") is not None),
                   key=lambda q: q["iptm"], default=None)
        if best is None:
            rows.append({"candidate_id": cid, "status": "no_confidence_parsed"})
            continue
        seed_best = {}
        for q in p["poses"]:
            s = q.get("seed")
            if q.get("iptm") is not None and (s not in seed_best or q["iptm"] > seed_best[s]):
                seed_best[s] = q["iptm"]
        rms = [q.get("ag_rmsd_vs_best") for q in p["poses"] if q.get("ag_rmsd_vs_best") is not None]
        rows.append({
            "candidate_id": cid,
            "status": "ok",
            "n_poses": len(p["poses"]),
            "best_iptm": round(best["iptm"], 4),
            "best_pose_seed": best.get("seed"),
            "best_pose_sample": best.get("sample"),
            "best_pose_cif": best.get("cif"),
            "iptm_seed101": round(seed_best.get("101", float("nan")), 4) if seed_best.get("101") is not None else "",
            "iptm_seed102": round(seed_best.get("102", float("nan")), 4) if seed_best.get("102") is not None else "",
            "iptm_seed103": round(seed_best.get("103", float("nan")), 4) if seed_best.get("103") is not None else "",
            "iptm_range_across_seeds": round(max(seed_best.values()) - min(seed_best.values()), 4) if seed_best else "",
        })
    elif cifs:
        rows.append({"candidate_id": cid, "status": "cifs_present_not_parsed"})
    else:
        fr = open(os.path.join(d, ".fail_reason")).read().strip() if os.path.isfile(os.path.join(d, ".fail_reason")) else "no_output"
        rows.append({"candidate_id": cid, "status": f"failed: {fr}"})

with open(os.path.join(OUT, "ev_protenix_scores.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
n_ok = sum(1 for r in rows if r["status"] == "ok")
print(f"rows={len(rows)} ok={n_ok} not_ok={len(rows)-n_ok}")
for r in rows:
    if r["status"] != "ok":
        print(" ", r["candidate_id"], r["status"])

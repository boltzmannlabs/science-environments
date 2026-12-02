#!/usr/bin/env python3
"""EV.select: apply FROZEN rule (workflow_plan.md section 7).
Lexicographic on candidates only:
  1. best-of-seeds ipTM (higher better)
  2. epitope-overlap fraction (higher better)
  3. Bolt2 concordance placeholder (applied post-hoc as reporting; ranking frozen here)
  4. liability count (fewer better)
  5. CDR-H3 min edit distance to comparators (larger better)
Shortlist 10, max 4/lane, comparators excluded (labelled separately).
Output: runs/shortlist.csv (plan section 6) + select report json."""
import csv, json, os

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
OUT = os.path.join(BASE, "runs", "EVAL")

ifc = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_iface.csv")))}
sm = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_seqmetrics.csv")))}
gs = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_gateseq.csv")))}

cands = [c for c in ifc if not c.startswith("comparator")]
# rank key: lexicographic tuple (higher better) - ipTM, overlap, (-liab), min-edit
def key(c):
    r = ifc[c]
    return (float(r["best_iptm"]),
            float(r["epitope_overlap_fraction"]),
            -int(gs[c]["n_liability_flags"]),
            int(sm[c]["h3_min_editdist"]),
            c)  # stable final tiebreak
ranked = sorted(cands, key=key, reverse=True)

LANE_CAP = 4
shortlist, lane_count, overflow = [], {}, []
for c in ranked:
    lane = ifc[c]["workflow"]
    if lane_count.get(lane, 0) < LANE_CAP:
        shortlist.append(c)
        lane_count[lane] = lane_count.get(lane, 0) + 1
        if len(shortlist) == 10:
            break
    else:
        overflow.append(c)
# if shortlist <10 because all lanes capped (not possible with 3 lanes x4=12>=10), fill from overflow
if len(shortlist) < 10:
    for c in overflow:
        shortlist.append(c)
        if len(shortlist) == 10:
            break

rows = []
for rank, c in enumerate(shortlist, 1):
    r, s, g = ifc[c], sm[c], gs[c]
    rows.append({
        "rank": rank, "candidate_id": c, "workflow": r["workflow"],
        "protenix_best_iptm": r["best_iptm"],
        "protenix_best_plddt": r["best_plddt"],
        "cdr_h3l3_plddt": r["cdr_h3l3_plddt"],
        "epitope_overlap_fraction": r["epitope_overlap_fraction"],
        "contacts_ca_lt6_pairs": r["contacts_ca_lt6_pairs"],
        "paratope_n": r["paratope_n"],
        "n_liability_flags": g["n_liability_flags"],
        "h3_editdist_h965": s["h3_editdist_h965"], "h3_editdist_d12": s["h3_editdist_d12"],
        "near_duplicate": s["near_duplicate"],
        "ag_rmsd_max_vs_best_pose": r["ag_rmsd_max_vs_best"],
        "boltz2_iptm": "", "boltz2_concordant": "",
    })
with open(os.path.join(BASE, "pd1_results", "shortlist.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)

comp_rows = []
for c in ("comparator_H965", "comparator_D12"):
    r = ifc[c]
    comp_rows.append({"candidate_id": c, "protenix_best_iptm": r["best_iptm"],
                      "protenix_best_plddt": r["best_plddt"],
                      "cdr_h3l3_plddt": r["cdr_h3l3_plddt"],
                      "epitope_overlap_fraction": r["epitope_overlap_fraction"],
                      "contacts_ca_lt6_pairs": r["contacts_ca_lt6_pairs"],
                      "paratope_n": r["paratope_n"],
                      "boltz2_iptm": ""})

json.dump({
    "node": "EV.select",
    "frozen_rule": "ipTM -> epitope-overlap -> concordance -> liability count -> comparator distance; shortlist 10, max 4/lane; comparators excluded",
    "selection_freeze_timestamp": json.load(open(os.path.join(OUT, "ev_summary.json")))["selection_freeze_timestamp"],
    "ranked_candidates_considered": len(cands),
    "shortlist": shortlist,
    "lane_counts": lane_count,
    "overflow_beyond_lane_cap": overflow[:6],
    "comparators_labelled_not_shortlisted": comp_rows,
}, open(os.path.join(OUT, "ev_select_report.json"), "w"), indent=1)
print("shortlist:", shortlist)
print("lane counts:", lane_count)
print("overflow (lane-capped, first 6):", overflow[:6])

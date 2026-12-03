#!/usr/bin/env python3
"""EV.select run004 dual-cap extension (COND-2).

Frozen rank rule identical to ev_select_frozen_copy.py (cd29f5cd rebased):
  1. best ipTM (higher), 2. epitope-overlap (higher), 3. fewer liability flags,
  4. larger min comparator CDR-H3 edit distance; stable id tiebreak.
NEW: BOTH shortlist readings emitted:
  - cap_then_fill (frozen prior behavior): lane cap 4, overflow fills to 10
  - strict_cap: lane cap 4 hard (no overflow fill; shortlist may be < 10)
Comparators never shortlisted. Selection freeze timestamp written BEFORE any
refinement/concordance outcome inspection (stop condition of G1.S1).
"""
import csv, json, os, time
BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
OUT = os.path.join(BASE, "runs", "EVAL")
RES = os.path.join(BASE, "pd1_results")
os.makedirs(RES, exist_ok=True)

ifc = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_iface.csv")))}
sm = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_seqmetrics.csv")))}
gs = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_gateseq.csv")))}
cands = [c for c in ifc if not c.startswith("comparator")]

def key(c):
    r = ifc[c]
    return (float(r["best_iptm"]), float(r["epitope_overlap_fraction"]),
            -int(gs[c]["n_liability_flags"]), int(sm[c]["h3_min_editdist"]), c)
ranked = sorted(cands, key=key, reverse=True)
LANE_CAP, SIZE = 4, 10

# reading 1: cap-then-fill (prior frozen behavior)
sl_a, lane_count, overflow = [], {}, []
for c in ranked:
    lane = ifc[c]["workflow"]
    if lane_count.get(lane, 0) < LANE_CAP:
        sl_a.append(c); lane_count[lane] = lane_count.get(lane, 0) + 1
        if len(sl_a) == SIZE: break
    else:
        overflow.append(c)
if len(sl_a) < SIZE:
    for c in overflow:
        sl_a.append(c)
        if len(sl_a) == SIZE: break
# reading 2: strict cap (no fill)
sl_b, lane_count_b, overflow_b = [], {}, []
for c in ranked:
    lane = ifc[c]["workflow"]
    if lane_count_b.get(lane, 0) < LANE_CAP:
        sl_b.append(c); lane_count_b[lane] = lane_count_b.get(lane, 0) + 1
        if len(sl_b) == SIZE: break
    else:
        overflow_b.append(c)

freeze_ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

def rows_for(sl):
    rows = []
    for rank, c in enumerate(sl, 1):
        r, s, g = ifc[c], sm[c], gs[c]
        rows.append({"rank": rank, "candidate_id": c, "workflow": r["workflow"],
            "protenix_best_iptm": r["best_iptm"], "protenix_best_plddt": r["best_plddt"],
            "cdr_h3l3_plddt": r["cdr_h3l3_plddt"],
            "epitope_overlap_fraction": r["epitope_overlap_fraction"],
            "contacts_ca_lt6_pairs": r["contacts_ca_lt6_pairs"], "paratope_n": r["paratope_n"],
            "n_liability_flags": g["n_liability_flags"],
            "h3_editdist_h965": s["h3_editdist_h965"], "h3_editdist_d12": s["h3_editdist_d12"],
            "h3_min_editdist": s["h3_min_editdist"],
            "near_duplicate": s["near_duplicate"],
            "ag_rmsd_max_vs_best_pose": r["ag_rmsd_max_vs_best"],
            "boltz2_iptm": "", "boltz2_concordant": ""})
    return rows

rows_a, rows_b = rows_for(sl_a), rows_for(sl_b)
def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
write_csv(os.path.join(RES, "shortlist_cap_then_fill.csv"), rows_a)
write_csv(os.path.join(RES, "shortlist_strict_cap.csv"), rows_b)
# canonical deliverable shortlist.csv = strict-cap reading, labelled
write_csv(os.path.join(RES, "shortlist.csv"), rows_b)
with open(os.path.join(RES, "shortlist_README.txt"), "w") as f:
    f.write("shortlist.csv = strict-cap reading (cap 4/lane, no overflow fill).\n"
            "shortlist_cap_then_fill.csv = cap-then-fill reading (prior frozen behavior).\n"
            "Both readings emitted per COND-2; selection frozen at " + freeze_ts + " (UTC)\n"
            "BEFORE refinement/concordance outcome inspection.\n")

comp_rows = []
for c in ("comparator_H965", "comparator_D12"):
    r = ifc[c]
    comp_rows.append({"candidate_id": c, "protenix_best_iptm": r["best_iptm"],
        "protenix_best_plddt": r["best_plddt"], "cdr_h3l3_plddt": r["cdr_h3l3_plddt"],
        "epitope_overlap_fraction": r["epitope_overlap_fraction"],
        "contacts_ca_lt6_pairs": r["contacts_ca_lt6_pairs"], "paratope_n": r["paratope_n"]})

report = {
    "node": "EV.select run004 dual-cap extension",
    "frozen_rule": "ipTM -> epitope-overlap -> liability count -> comparator distance; size 10, cap 4/lane",
    "selection_freeze_timestamp": freeze_ts,
    "ranked_candidates_considered": len(cands),
    "cap_then_fill": {"shortlist": sl_a, "lane_counts": lane_count, "size": len(sl_a)},
    "strict_cap": {"shortlist": sl_b, "lane_counts": lane_count_b, "size": len(sl_b),
                    "overflow_beyond_lane_cap": overflow_b[:12]},
    "comparators_labelled_not_shortlisted": comp_rows,
}
json.dump(report, open(os.path.join(OUT, "ev_select_report_run004.json"), "w"), indent=1)
print(json.dumps({"cap_then_fill": sl_a, "strict_cap": sl_b, "freeze": freeze_ts}, indent=1))

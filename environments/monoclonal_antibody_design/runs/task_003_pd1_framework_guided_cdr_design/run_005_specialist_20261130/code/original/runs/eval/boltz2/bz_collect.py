#!/usr/bin/env python3
"""EV.boltz2 collect: parse confidence jsons, compute concordance vs Protenix
ranking on the shortlist (sign agreement of pairwise rank comparisons), update
runs/shortlist.csv with boltz2 columns, write ev_boltz2_summary.json."""
import csv, json, os

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
OUT = os.path.join(BASE, "runs", "EVAL")
BZ = os.path.join(OUT, "boltz2")

sl = list(csv.DictReader(open(os.path.join(BASE, "pd1_results", "shortlist.csv"))))
ids = [r["candidate_id"] for r in sl] + ["comparator_H965", "comparator_D12"]

iptm = {}
for cid in ids:
    cj = os.path.join(BZ, cid, f"boltz_results_{cid}", "predictions", cid, f"confidence_{cid}_model_0.json")
    d = json.load(open(cj))
    # antibody-antigen interface focus: mean of A-C and B-C pair iptm (A=VH,B=VL,C=PD1)
    pc = d.get("pair_chains_iptm")
    if isinstance(pc, dict):
        ab_ag = (pc["0"]["2"] + pc["1"]["2"]) / 2
    elif pc:
        ab_ag = (pc[0][2] + pc[1][2]) / 2
    else:
        ab_ag = None
    iptm[cid] = {"iptm": d["iptm"], "ab_ag_pair_iptm": ab_ag,
                 "complex_plddt": d["complex_plddt"]}

# concordance: sign agreement between Protenix best_iptm and Bolt2 iptm over all
# shortlist pairs; also vs ab-ag pair iptm
def concord(metric_key):
    agree = disagree = 0
    for i in range(len(sl)):
        for j in range(i + 1, len(sl)):
            a, b = sl[i]["candidate_id"], sl[j]["candidate_id"]
            dp = float(sl[i]["protenix_best_iptm"]) - float(sl[j]["protenix_best_iptm"])
            db = iptm[a][metric_key] - iptm[b][metric_key]
            if dp == 0 or db == 0:
                continue
            if (dp > 0) == (db > 0):
                agree += 1
            else:
                disagree += 1
    return agree, disagree

ag1, di1 = concord("iptm")
ag2, di2 = concord("ab_ag_pair_iptm")

for r in sl:
    c = r["candidate_id"]
    r["boltz2_iptm"] = round(iptm[c]["iptm"], 4)
    r["boltz2_ab_ag_pair_iptm"] = round(iptm[c]["ab_ag_pair_iptm"], 4)
    r["boltz2_complex_plddt"] = round(iptm[c]["complex_plddt"], 4)
with open(os.path.join(BASE, "pd1_results", "shortlist.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(sl[0].keys()))
    w.writeheader(); w.writerows(sl)

summary = {
    "node": "EV.boltz2",
    "records": len(ids), "ok": len(iptm), "failed": 0,
    "protocol": "boltz2 (env struct-filter) seed 37, single-seq offline MSA per chain, "
                "matched layout A=VH B=VL C=PD-1, recycling 3, sampling 200, 1 sample",
    "scores": iptm,
    "concordance": {
        "definition": f"sign agreement of pairwise Protenix-best-ipTM vs Bolt2 ordering on the {len(sl)}-candidate shortlist ({len(sl)*(len(sl)-1)//2} pairs)",
        "global_iptm": {"agree": ag1, "disagree": di1, "fraction": round(ag1 / max(ag1 + di1, 1), 4)},
        "ab_ag_pair_iptm": {"agree": ag2, "disagree": di2, "fraction": round(ag2 / max(ag2 + di2, 1), 4)},
    },
    "comparators": {c: iptm[c] for c in ("comparator_H965", "comparator_D12")},
}
json.dump(summary, open(os.path.join(OUT, "ev_boltz2_summary.json"), "w"), indent=1)
print(f"boltz2 12/12 ok; concordance global={ag1}/{ag1+di1}, ab-ag pair={ag2}/{ag2+di2}")
print("comps:", {c: round(iptm[c]['iptm'],4) for c in ('comparator_H965','comparator_D12')})

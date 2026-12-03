#!/usr/bin/env python3
"""E3.prep: write Boltz-2 yamls for shortlist + comparators (matched protocol).
Layout identical to prior campaign: single-sequence (msa: empty), no templates,
chains A=VH B=VL C=PD-1(25-150) for every record including comparators."""
import csv, json, os

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
OUT = os.path.join(BASE, "runs", "EVAL")
BZ = os.path.join(OUT, "boltz2")
os.makedirs(BZ, exist_ok=True)

manifest = {r["candidate_id"]: r for r in json.load(open(os.path.join(OUT, "ev_manifest.json")))["records"]}
sl = list(csv.DictReader(open(os.path.join(BASE, "pd1_results", "shortlist.csv"))))
ids = [r["candidate_id"] for r in sl] + ["comparator_H965", "comparator_D12"]

for cid in ids:
    r = manifest[cid]
    y = os.path.join(BZ, cid, f"{cid}.yaml")
    os.makedirs(os.path.dirname(y), exist_ok=True)
    with open(y, "w") as f:
        f.write(f"# Boltz-2 input | fresh campaign task_003 EV cross-check | {cid}\n")
        f.write("# Matched protocol: single-sequence (msa: empty), no templates/constraints; chains A=VH B=VL C=PD-1 for all records.\n")
        f.write("version: 1\nsequences:\n")
        for pid, seq in (("A", r["vh"]), ("B", r["vl"]),
                         ("C", "LDSPDRPWNPPTFSPALLVVTEGDNATFTCSFSNTSESFVLNWYRMSPSNQTDKLAAFPEDRSQPGQDCRFRVTQLPNGRDFHMSVVRARRNDSGTYLCGAISLAPKAQIKESLRAELRVTERRAE")):
            f.write(f'  - protein:\n      id: {pid}\n      sequence: "{seq}"\n      msa: empty\n')
    print("wrote", y)
print(f"total {len(ids)} yamls (shortlist {len(sl)} + comparators 2)")

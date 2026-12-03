#!/usr/bin/env python3
"""Build boltz2 YAMLs for shortlist + comparators (matched layout, offline single-seq)."""
import csv, json, os

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_003_pd1_framework_guided_cdr_design"
OUT = os.path.join(BASE, "runs", "EVAL")
PD1 = "LDSPDRPWNPPTFSPALLVVTEGDNATFTCSFSNTSESFVLNWYRMSPSNQTDKLAAFPEDRSQPGQDCRFRVTQLPNGRDFHMSVVRARRNDSGTYLCGAISLAPKAQIKESLRAELRVTERRAE"

manifest = {r["candidate_id"]: r for r in json.load(open(os.path.join(OUT, "ev_manifest.json")))["records"]}
sl = [r["candidate_id"] for r in csv.DictReader(open(os.path.join(BASE, "runs", "shortlist.csv")))]
ids = sl + ["comparator_H965", "comparator_D12"]

for cid in ids:
    d = os.path.join(OUT, "boltz2", cid)
    os.makedirs(d, exist_ok=True)
    rec = manifest[cid]
    y = os.path.join(d, f"{cid}.yaml")
    with open(y, "w") as f:
        f.write(f"# Boltz-2 input | task_003 EV cross-check | {cid} ({rec['label']})\n"
                "# Matched protocol: single-sequence (msa: empty), no templates/constraints; "
                "identical chain layout A=VH B=VL C=PD-1 for all records.\n"
                "version: 1\nsequences:\n")
        for pid, name, seq in (("A", "VH", rec["vh"]), ("B", "VL", rec["vl"]), ("C", "PD1", PD1)):
            f.write(f"  - protein:\n      id: {pid}\n      sequence: \"{seq}\"\n      msa: empty\n")
print(f"wrote {len(ids)} yaml files")

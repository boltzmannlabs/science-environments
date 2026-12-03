#!/usr/bin/env python3
"""ANARCI numbering for all EV records. Writes {id: {vh: {...}, vl: {...}}} json.
Run with diffab env python. argv[1] = output json path."""
import json, os, sys

from anarci import anarci

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
MANIFEST_IN = os.path.join(BASE, "runs", "EVAL", "ev_manifest.partial.json")

def number(seq):
    """Return dict with kabat/chothia regions + identity."""
    out = {}
    for scheme in ("kabat", "chothia"):
        aligned, details, _hit = anarci([("q", seq)], scheme=scheme, assign_germline=False)
        if not details or not details[0]:
            raise RuntimeError(f"ANARCI failed for scheme {scheme}")
        d = details[0][0]
        alist = aligned[0][0]
        if alist is None:
            raise RuntimeError("ANARCI aligned None")
        regions = alist[0]
        out[f"{scheme}_regions"] = [[list(p), a] for p, a in regions]  # json-safe
        out["chain_type"] = d["chain_type"]
    # kabat identity of query vs its own numbering (germline not assigned)
    return out

# records come from a partial manifest written by ev_prep before this runs
partial = json.load(open(MANIFEST_IN))
res = {}
for rec in partial["records"]:
    entry = {}
    for chain in ("vh", "vl"):
        entry[chain] = number(rec[chain])
        # identity pct: fraction of numbered positions that are non-gap vs seq length
        n_num = len(entry[chain]["kabat_regions"])
        entry[chain]["kabat_identity_pct"] = round(100.0 * n_num / len(rec[chain]), 2)
    res[rec["candidate_id"]] = entry
    print(rec["candidate_id"], entry["vh"]["chain_type"], entry["vl"]["chain_type"], flush=True)

json.dump(res, open(sys.argv[1], "w"))
print("wrote", sys.argv[1], len(res), "records")

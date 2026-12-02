#!/bin/bash
# S_boltz2_predict: Boltz2 Fv structures were predicted via the Boltzmann
# platform (13 remote jobs; job map in results/raw/boltz2_job_map.json) and
# downloaded to results/structures/. This local stage verifies each model's
# sequence identity against its submitted VH/VL instead of re-predicting.
set -euo pipefail
TASK=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign
python3 - "$TASK" <<'PY'
import json, os, sys
TASK = sys.argv[1]
panel = json.load(open(os.path.join(TASK, "results/raw/boltz2_panel.json")))
T2O = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H',
       'ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def seqof(path, chain):
    s, seen = [], set()
    for l in open(path):
        if l.startswith("ATOM") and l[21] == chain:
            r = l[17:20].strip()
            if r in T2O:
                rn = l[22:27]
                if rn not in seen:
                    seen.add(rn); s.append(T2O[r])
    return "".join(s)
count = 0
for p in panel["panel"]:
    path = os.path.join(TASK, "results/structures", p["id"] + ".pdb")
    assert os.path.getsize(path) > 10000, p["id"]
    a, b = seqof(path, "A"), seqof(path, "B")
    assert a == p["vh"] and b == p["vl"], (p["id"], a[:20], b[:20])
    count += 1
print(f"verified {count} Boltz2 models: exact VH/VL identity")
jobs = json.load(open(os.path.join(TASK, "results/raw/boltz2_job_map.json")))
with open(os.path.join(TASK, "results/raw/boltz2_jobs.json"), "w") as f:
    json.dump({"verified_models": count, "job_map": jobs["jobs"],
               "excluded": jobs["invalid_excluded"],
               "remote_execution": "Boltzmann Boltz-2 platform jobs; no local GPU stage"}, f, indent=1)
print("wrote results/raw/boltz2_jobs.json")
PY

#!/usr/bin/env python3
"""Re-copy per-candidate boltz_argv.json with candidate-prefixed names (basename collision fix)."""
import shutil, os, hashlib

T = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_002_pdl1_epitope_targeted_scfv_design"
R = f"{T}/pdl1_results"
SCREENED = ['cand_002','cand_021','cand_034','cand_038','cand_050','cand_053','cand_061','cand_073']

# remove stale unprefixed copy
stale = f"{R}/raw_outputs/boltz_argv.json"
if os.path.exists(stale):
    os.remove(stale)
for cid in SCREENED:
    src = f"{T}/evaluation/boltz2/{cid}/boltz_argv.json"
    shutil.copy2(src, f"{R}/raw_outputs/{cid}_boltz_argv.json")
print("argv copies:", sorted(f for f in os.listdir(f"{R}/raw_outputs") if f.endswith("boltz_argv.json")))

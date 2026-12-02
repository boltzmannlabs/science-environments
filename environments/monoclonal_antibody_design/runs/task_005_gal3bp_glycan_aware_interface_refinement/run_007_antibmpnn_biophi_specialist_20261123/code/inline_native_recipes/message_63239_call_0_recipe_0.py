import json, shutil, subprocess, hashlib
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
# COPY full recovery workspace to a versioned sibling with correct ledger declared from scratch
V2=ORIG/"benchmark_recovery_20261126T050919Z_v2"
if V2.exists():
    print("V2 already exists - inspect"); print([p.name for p in V2.iterdir()])
else:
    shutil.copytree(REC,V2,ignore=shutil.ignore_patterns('.execution','monitor'))
    # keep original .execution as archived evidence inside V2
    shutil.copytree(REC/'.execution', V2/'archived_original_execution')
    print("V2 created at",V2)
    print("top:",[p.name for p in V2.iterdir()])
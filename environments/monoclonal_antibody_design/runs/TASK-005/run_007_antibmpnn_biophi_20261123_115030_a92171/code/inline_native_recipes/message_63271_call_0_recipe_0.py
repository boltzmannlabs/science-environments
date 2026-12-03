import json, shutil, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
EXEC=REC/'.execution'
# Archive current ledger (contains the path-mismatch planning attempt, no final review)
bak=REC/'archived_execution_path_mismatch_20261126T0520Z'
if not bak.exists():
    shutil.copytree(EXEC,bak)
    print("archived current ledger to",bak)
# Move current .execution aside; ledger will create a fresh one
old=REC/'legacy_execution_path_mismatch'
if not old.exists(): shutil.move(str(EXEC),str(old))
print("fresh ledger will init at",EXEC)
print("legacy preserved at",old)
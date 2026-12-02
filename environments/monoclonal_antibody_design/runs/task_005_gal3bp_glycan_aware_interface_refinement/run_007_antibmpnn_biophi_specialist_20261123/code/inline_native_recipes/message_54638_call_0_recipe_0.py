import subprocess
from pathlib import Path
arch = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture")
# Search all python for return deletion / rekey capability
r = subprocess.run(["grep","-rn","-E","DELETE FROM returns|delete_return|remove_return|rekey|re-key|UPDATE returns",str(arch),"--include=*.py"], capture_output=True, text=True)
print("supported return-modify code:", r.stdout or "(none found)")
# All ledger subcommands (definitive)
r2 = subprocess.run(["/home/boltzmann10/anaconda3/bin/python",str(arch/"execution_runtime/ledger.py"),"--root","/tmp/x","-h"], capture_output=True, text=True)
import re
line=[l for l in r2.stdout.splitlines() if '{' in l and '}' in l]
print("ledger subcommands:", line)
# native state.db is NOT being touched; confirm ledger DB path
print("\nLedger DB (task-owned, not native state.db):", Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/.execution/ledger.sqlite3").exists())
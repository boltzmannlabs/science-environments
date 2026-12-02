import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
cc = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "check-complete"], capture_output=True, text=True).stdout)
print("check-complete:", json.dumps(cc))
d = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "status"], capture_output=True, text=True).stdout)
active = [(s["id"], s["state"]) for s in d["stages"] if s["superseded_by"] is None]
print("active stages:")
for a in sorted(active): print(" ", a)
print("reviews:", len(d.get("reviews", [])), "| worker coverage:", d.get("worker_coverage"))
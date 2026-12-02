import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r = subprocess.run([Py, Ledger, "--root", ROOT, "check-complete"], capture_output=True, text=True)
print(json.dumps(json.loads(r.stdout), indent=1))
d = json.loads(subprocess.run([Py, Ledger, "--root", ROOT, "status"], capture_output=True, text=True).stdout)
active = [(s["id"], s["state"]) for s in d["stages"] if s["state"] in ("completed","blocked","failed","waiting_remote","validating")]
for a in active: print(a)
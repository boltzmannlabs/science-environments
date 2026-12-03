import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
cc = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "check-complete"], capture_output=True, text=True).stdout)
print(json.dumps(cc))
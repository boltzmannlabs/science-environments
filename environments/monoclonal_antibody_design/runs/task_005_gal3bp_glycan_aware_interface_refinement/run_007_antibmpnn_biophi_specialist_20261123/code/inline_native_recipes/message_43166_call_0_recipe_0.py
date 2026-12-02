import json, subprocess, time
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# check progress of local stages
time.sleep(45)
print(run("reconcile")[1][:300])
d = json.loads(run("status")[1]); print([(s["id"], s["state"]) for s in d["stages"] if s["state"] in ("running","launching","validating","failed")])
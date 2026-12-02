import json, subprocess, csv
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
print(run("reconcile")[1][:200])
rc, out = run("validate", "--stage", "e-tc05-prodigy-v2", "--evidence", str(ROOT/"execution/e-tc05-prodigy_evidence.json"))
print("prodigy-v2:", rc, out[:250])
d = json.loads(run("status")[1]); print([(s["id"], s["state"]) for s in d["stages"] if s["state"] not in ("planned","blocked","failed")])
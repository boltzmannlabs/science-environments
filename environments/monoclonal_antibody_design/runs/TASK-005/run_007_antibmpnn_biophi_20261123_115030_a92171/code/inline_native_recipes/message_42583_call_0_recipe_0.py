import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# record the succeeded job under v3 (remote stage needs its job receipt)
print(run("record-job", "--stage", "e-s1-control-v3", "--job-id", "6b045803e20bc548f6f4f2d7", "--state", "succeeded")[1][:200])
rc, out = run("validate", "--stage", "e-s1-control-v3", "--evidence", str(ROOT/"execution/e-s1-control-v3_evidence.json"))
print("validate:", rc, out[:250])
d = json.loads(run("status")[1]); print([(s["id"], s["state"]) for s in d["stages"] if s["state"] not in ("planned",)])
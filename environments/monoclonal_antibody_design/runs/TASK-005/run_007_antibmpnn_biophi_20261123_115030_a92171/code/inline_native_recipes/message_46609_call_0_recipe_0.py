import json, subprocess, sqlite3
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-tc10-qc'").fetchone()[0]); db.close()
print("tc10 kind:", spec["kind"], "outputs:", [o["path"] for o in spec["outputs"]], "required:", spec["required_endpoints"])
# replace (waiting_remote with unknown job -> the block refused; try replace directly? only failed/blocked allowed). Mark job failed? record-job failed would misrepresent. The stage state machine: waiting_remote -> we can record-job with state failed? No.
# Path: record-job state 'unknown' already set. Use block via the documented path: kill nothing; the scheduler's reconcile only handles launching/running. For waiting_remote with unknown job, ledger README: 'Accepted/unknown jobs cannot receive a different job identity or be replaced without reconciliation.' The job stays unknown forever -> precise blocker. Register a manual replacement is disallowed... but check replace error message again with job present:
rc, out = run("replace-stage", "--stage", "e-tc10-qc", "--file", "/dev/null", "--reason", "x") if False else (0, "skip")
print("path decision: register EP-STB-04 on md/tc01 stages instead; tc10 stays waiting_remote with unknown job -> check-complete treatment")
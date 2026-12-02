import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# The unknown job blocks replacement by design. The contract for stop_polling/status-check errors: report blocker, keep ID, no resubmission.
# Since tc10 has NO required endpoints, its waiting_remote state only affects check-complete's live-job scan.
# Try recording the job as 'failed'? That would misrepresent transport-unknown as failed. Keep unknown; check how check-complete treats it.
rc, out = run("check-complete")
print("check-complete:", rc); print(json.dumps(json.loads(out), indent=1)[:1500] if out.startswith("{") else out[:1500])
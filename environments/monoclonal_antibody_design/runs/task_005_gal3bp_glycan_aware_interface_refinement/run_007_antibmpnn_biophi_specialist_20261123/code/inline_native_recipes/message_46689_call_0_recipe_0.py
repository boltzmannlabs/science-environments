import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# The tc10 job is transport-unknown; contract says recheck same ID only on explicit new request. The status-check error path says: report blocker, END attempt.
# But 'unknown' state keeps the stage waiting_remote forever. Look at record-job: states include 'unknown'. Terminal? No. The ledger forbids replace while a job row exists in accepted/running/unknown.
# The most honest permitted action: try one more status poll of the SAME job (new turn = explicit continuation request from the user authorizes a recheck of the same ID; not a resubmission).
print("will re-poll same job ID once in next step")
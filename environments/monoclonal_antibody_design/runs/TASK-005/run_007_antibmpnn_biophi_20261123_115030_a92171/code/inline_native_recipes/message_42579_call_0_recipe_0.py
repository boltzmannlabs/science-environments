import json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
new = json.loads((ROOT/"execution/e-s1-control-v3.json").read_text())
new["version"] = new["version"] + " | declared-output fix: receipt file slot (v3)"
(ROOT/"execution/e-s1-control-v3.json").write_text(json.dumps(new, indent=1))
rc, out = run("replace-stage", "--stage", "e-s1-control-v2", "--file", str(ROOT/"execution/e-s1-control-v3.json"), "--reason", "Diagnosis: directory output unverifiable by file-only checks (same job, same pass rule; declared-output contract fix only).")
print("replace:", rc, out[:200])
rc, out = run("validate", "--stage", "e-s1-control-v3", "--evidence", str(ROOT/"execution/e-s1-control-v3_evidence.json"))
print("validate:", rc, out[:200])
import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
spec = json.load(open(ROOT/"execution/e-tc02-chem-v3.json"))
spec["version"] = spec.get("version","") + " | declared-output inventory fix (v3)"
(ROOT/"execution/e-tc02-chem-v3.json").write_text(json.dumps(spec, indent=1))
rc, out = run("replace-stage", "--stage", "e-tc02-chem-v2", "--file", str(ROOT/"execution/e-tc02-chem-v3.json"), "--reason", "Diagnosis: placeholder per-arm output unverifiable by file-only checks. Same completed computation (attempt 942563d9 exit 0; outputs on disk, re-hashed); slot outputs now inventory + summary copy. Declared-output contract fix only.")
print("replace:", rc, out[:200])
rc, out = run("validate", "--stage", "e-tc02-chem-v3", "--evidence", str(ROOT/"execution/e-tc02-chem-v3_evidence.json"))
print("validate:", rc, out[:250])
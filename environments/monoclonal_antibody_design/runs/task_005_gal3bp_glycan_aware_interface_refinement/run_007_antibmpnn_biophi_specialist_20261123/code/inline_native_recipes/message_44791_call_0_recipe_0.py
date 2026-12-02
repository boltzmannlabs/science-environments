import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
spec = json.load(open(ROOT/"execution/e-stabddg-optional-v2.json"))
spec["version"] = spec.get("version","") + " | optional-tier drop registration (tool-selected replacements; not exact Mut1)"
(ROOT/"execution/e-stabddg-optional-v2.json").write_text(json.dumps(spec, indent=1))
rc, out = run("replace-stage", "--stage", "e-stabddg-optional", "--file", str(ROOT/"execution/e-stabddg-optional-v2.json"), "--reason", "Optional tier dropped per frozen fallback: wrapper chooses its own replacement amino acids (L58Y returned, not Mut1's L58D); exact control delta not requestable; sign unverifiable. Manual-kind registration of the tier note.")
print("replace:", rc, out[:200])
rc, out = run("validate", "--stage", "e-stabddg-optional-v2", "--evidence", str(ROOT/"execution/e-stabddg-optional-v2_evidence.json"))
print("validate:", rc, out[:250])
import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# The v3 stage is a remote-kind stage whose outputs exist on disk (evidence files); manual stages allow validate from planned.
# Check the kind:
d = json.loads(run("status")[1])
v3 = [s for s in d["stages"] if s["id"]=="e-s1-control-v3"]
print(v3)

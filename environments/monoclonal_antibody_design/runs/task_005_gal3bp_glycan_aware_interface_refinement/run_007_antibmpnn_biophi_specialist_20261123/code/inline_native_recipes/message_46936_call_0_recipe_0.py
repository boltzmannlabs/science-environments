import subprocess, json
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
# run s11 through the scheduler for the receipt (idempotent)
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
import sqlite3
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-benchmark-csv'").fetchone()[0]); db.close()
print("benchmark-csv outputs:", [o["path"] for o in spec["outputs"]], "| deps:", spec["depends_on"], "| required:", spec["required_endpoints"])
# deps reference old stage ids (e-tc02-chem, e-tc03-sasa, e-tc05-prodigy...). Those were superseded; resolved_stage remaps. Schedule and see.
rc, out = run("schedule", "--max-local", "1", "--cpu", "1", "--ram-mb", "2048", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:400])
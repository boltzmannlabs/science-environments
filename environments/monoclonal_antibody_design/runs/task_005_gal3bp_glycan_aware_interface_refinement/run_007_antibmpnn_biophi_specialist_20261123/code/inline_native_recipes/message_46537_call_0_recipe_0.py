import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# tc04-md-v2 spec requires the 4 MD endpoints; move them into its evidence (analysis outputs exist; but STB-01 evidence path must be in artifacts of THIS stage). Simplest: give tc04-md-v2 the endpoints with evidence_path md_analysis.json (file exists and is in artifacts? no). Add md_analysis.json to tc04 evidence artifacts? It is a producer of raw trajectories; the analysis stage owns the endpoints. Check spec required_endpoints:
import sqlite3
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-tc04-md-v2'").fetchone()[0]); db.close()
print("tc04 required:", spec["required_endpoints"])
spec2 = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "inspect"], capture_output=True, text=True).stdout or "{}") if False else None
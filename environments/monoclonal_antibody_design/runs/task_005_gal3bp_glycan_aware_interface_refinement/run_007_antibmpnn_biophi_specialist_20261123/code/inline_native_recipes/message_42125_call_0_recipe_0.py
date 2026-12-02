import json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
LOCK = "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r
print("reconcile:", run("reconcile").stdout.strip()[:300])
r = run("schedule", "--max-local", "2", "--cpu", "2", "--ram-mb", "2048", "--gpu-lock", LOCK)
print("schedule:", r.stdout.strip()[:400], r.stderr.strip()[:200])
import time; time.sleep(8)
print("reconcile:", run("reconcile").stdout.strip()[:300])
d = json.loads(run("status").stdout)
print([(s["id"], s["state"]) for s in d["stages"] if s["id"] in ("ga-reuse-library","p0-glycan")])
# check receipts
for a in sorted((ROOT/".execution/attempts").glob("*/finished.json")):
    print(a.parent.name, json.load(open(a)).get("exit_code"), json.load(open(a)).get("stage"))
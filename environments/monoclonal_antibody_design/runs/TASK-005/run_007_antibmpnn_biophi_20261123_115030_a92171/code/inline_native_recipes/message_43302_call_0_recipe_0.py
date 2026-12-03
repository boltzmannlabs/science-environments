import json, subprocess, hashlib, csv, time
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
# The v2 replacement is local-kind with command s07 -> the scheduler must run it once (idempotent parse only).
# Actually the script would rerun prodigy (~seconds, same outputs deterministic). Schedule it.
rc, out = run("schedule", "--max-local", "1", "--cpu", "1", "--ram-mb", "1024", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:300])
time.sleep(40)
print(run("reconcile")[1][:200])
rc, out = run("validate", "--stage", "e-tc05-prodigy-v2", "--evidence", str(ROOT/"execution/e-tc05-prodigy_evidence.json"))
print("validate:", rc, out[:250])
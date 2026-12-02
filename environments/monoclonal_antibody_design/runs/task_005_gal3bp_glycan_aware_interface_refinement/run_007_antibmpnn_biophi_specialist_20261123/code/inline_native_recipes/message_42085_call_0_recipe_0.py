import json, subprocess
ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
LOCK = "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock"
r = subprocess.run([Py, Ledger, "--root", ROOT, "schedule", "--max-local", "2", "--cpu", "2", "--ram-mb", "2048", "--gpu-lock", LOCK], capture_output=True, text=True)
print("schedule:", r.returncode, r.stdout.strip()[:600], r.stderr.strip()[:300])
r = subprocess.run([Py, Ledger, "--root", ROOT, "reconcile"], capture_output=True, text=True)
print("reconcile:", r.returncode, r.stdout.strip()[:600])
r = subprocess.run([Py, Ledger, "--root", ROOT, "status"], capture_output=True, text=True)
d = json.loads(r.stdout)
print([ (s["id"], s["state"]) for s in d["stages"] if s["id"] in ("ga-reuse-library","p0-glycan","e-build-arms")])
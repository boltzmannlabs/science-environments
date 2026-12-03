import json, subprocess, time
ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", ROOT, *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
print(run("reconcile")[1][:200])
rc, out = run("schedule", "--max-local", "1", "--cpu", "2", "--ram-mb", "4096", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:400])
time.sleep(30)
rc, out = run("reconcile"); print("reconcile:", out[:300])
d = json.loads(run("status")[1])
print([(s["id"], s["state"]) for s in d["stages"] if s["id"] in ("e-build-arms",)])
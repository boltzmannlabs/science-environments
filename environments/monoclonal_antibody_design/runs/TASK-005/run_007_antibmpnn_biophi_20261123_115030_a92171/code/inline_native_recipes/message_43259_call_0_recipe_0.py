import json, subprocess, time
ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", ROOT, *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
d = json.loads(run("status")[1]); print([(s["id"], s["state"]) for s in d["stages"] if "tc03" in s["id"]])
time.sleep(150)
print(run("reconcile")[1][:200])
d = json.loads(run("status")[1]); print([(s["id"], s["state"]) for s in d["stages"] if "tc03" in s["id"]])
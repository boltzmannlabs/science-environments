import subprocess, json
ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r = subprocess.run([Py, Ledger, "--root", ROOT, "record-job", "--stage", "e-s1-control", "--job-id", "6b045803e20bc548f6f4f2d7", "--state", "accepted"], capture_output=True, text=True)
print(r.stdout.strip())
# check local stages while remote runs
r = subprocess.run([Py, Ledger, "--root", ROOT, "status"], capture_output=True, text=True)
d = json.loads(r.stdout)
print([(s["id"], s["state"]) for s in d["stages"] if s["state"] not in ("planned",)])
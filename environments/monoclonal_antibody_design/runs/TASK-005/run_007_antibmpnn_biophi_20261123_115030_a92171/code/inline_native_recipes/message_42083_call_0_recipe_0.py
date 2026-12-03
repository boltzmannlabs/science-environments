import json, subprocess
ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
r = subprocess.run([Py, Ledger, "--root", ROOT, "reconcile"], capture_output=True, text=True)
print("reconcile:", r.returncode, r.stdout.strip()[:400], r.stderr.strip()[:200])
r = subprocess.run([Py, Ledger, "--root", ROOT, "status"], capture_output=True, text=True)
d = json.loads(r.stdout)
for s in d["stages"]:
    print(s.get("id"), s.get("state"))
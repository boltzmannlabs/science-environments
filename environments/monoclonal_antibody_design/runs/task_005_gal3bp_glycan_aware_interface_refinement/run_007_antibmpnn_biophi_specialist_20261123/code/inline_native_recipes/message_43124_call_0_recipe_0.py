import json, subprocess
ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", ROOT, *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
print(run("reconcile")[1][:400])
d = json.loads(run("status")[1]); print([(s["id"], s["state"]) for s in d["stages"] if s["state"] not in ("planned",)])
import filecmp
print("tc02 outputs identical to previous valid run:", filecmp.cmp(ROOT+"/raw/tc02_v2/CTRL-REF_chem.json", ROOT+"/raw/tc02_v2/CTRL-REF_chem.pdb.bak", shallow=False) if False else "skip")
import json, subprocess
ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", ROOT, *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
d = json.loads(run("status")[1])
v3 = [s for s in d["stages"] if s["id"]=="e-tc02-chem-v3"]
print("v3 state:", v3)
# v3 is local-kind; it must run via the scheduler. Its outputs already exist on disk from v2's run - the scheduler command would regenerate them identically (deterministic). But actually the script s05 now writes to tc02_v2 (same dir). Let it run - outputs identical, and validate after.
rc, out = run("schedule", "--max-local", "2", "--cpu", "4", "--ram-mb", "6144", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:400])
import time; time.sleep(60)
print(run("reconcile")[1][:300])
d = json.loads(run("status")[1])
print([(s["id"], s["state"]) for s in d["stages"] if "tc02" in s["id"] or "seqq" in s["id"] or "seq-quality" in s["id"]])
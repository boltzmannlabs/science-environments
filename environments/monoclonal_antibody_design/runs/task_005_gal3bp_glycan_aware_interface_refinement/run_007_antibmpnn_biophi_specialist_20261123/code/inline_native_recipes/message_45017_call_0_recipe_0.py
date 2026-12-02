import subprocess, json
ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", ROOT, *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
print(run("reconcile")[1][:400])
d = json.loads(run("status")[1]); print([(s["id"], s["state"]) for s in d["stages"] if s["id"]=="e-tc04-md"])
# quick single-replica smoke test before relaunch (CTRL-REF seed 1, direct, GPU idle)
import time
t0=time.time()
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && timeout 200 env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python -c \""
 "import json,os,sys\n"
 "src=open('code/s08_md.py').read()\n"
 "src=src.replace('ARMS = json.load(open(os.path.join(ROOT, \\\"inputs\\\", \\\"md_shortlist.json\\\")))[\\\"selected_arms\\\"]','ARMS=[\\\"CTRL-REF\\\"]')\n"
 "src=src.replace('for seed in (1,2,3):','for seed in (1,):')\n"
 "exec(compile(src,'s08','exec'))\n"
 "\""], capture_output=True, text=True)
print("smoke EXIT", r.returncode, f"{time.time()-t0:.0f}s"); print(r.stdout[-300:]); print("ERR", r.stderr[-300:])
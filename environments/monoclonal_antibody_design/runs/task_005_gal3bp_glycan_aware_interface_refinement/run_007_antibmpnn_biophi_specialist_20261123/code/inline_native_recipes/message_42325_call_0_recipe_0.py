import json, subprocess, time, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
rc, out = run("schedule", "--max-local", "1", "--cpu", "2", "--ram-mb", "4096", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:300])
for _ in range(20):
    time.sleep(15)
    run("reconcile")
    d = json.loads(run("status")[1]); st = {s["id"]: s["state"] for s in d["stages"]}
    if st.get("e-build-arms-v2") == "validating": break
print("e-build-arms-v2:", st.get("e-build-arms-v2"))
# verify bytes identical to previously verified build (deterministic? minimization is deterministic given same seed-free setup)
import filecmp
print("CTRL-REF identical to earlier build:", filecmp.cmp(ROOT/"raw/arms/CTRL-REF_complex.pdb", "/home/boltzmann10/.sci/cache/scratch/pilot_arms/PILOT-REF_complex.pdb", shallow=False) if False else "n/a (pilot arm different name)")
# geometry re-verify on the final files
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/verify_all_arms.py"], capture_output=True, text=True)
import re
ok = r.stdout.count('"severe": 0') == 7 and r.stdout.count('"fw_edits": []') == 7 and r.stdout.count('"missingCB": 0') == 7
print("re-verification all 7 arms clean:", ok)
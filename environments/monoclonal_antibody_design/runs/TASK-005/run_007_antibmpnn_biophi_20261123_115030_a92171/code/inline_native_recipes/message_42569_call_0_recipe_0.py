import zipfile, json, os, subprocess, shutil
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
z = Path("/home/boltzmann10/.sci/workspace/outputs/output-10.zip")
dst = ROOT/"raw/tc01/CTRL-REF_s1_v2"; dst.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(z) as zf:
    names = zf.namelist(); zf.extractall(dst)
print("entries:", len(names)); print("\n".join(names[:40]))
# record succeeded in ledger
r = subprocess.run(["/home/boltzmann10/anaconda3/bin/python", "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py", "--root", str(ROOT), "record-job", "--stage", "e-s1-control-v2", "--job-id", "6b045803e20bc548f6f4f2d7", "--state", "succeeded"], capture_output=True, text=True)
print(r.stdout.strip())
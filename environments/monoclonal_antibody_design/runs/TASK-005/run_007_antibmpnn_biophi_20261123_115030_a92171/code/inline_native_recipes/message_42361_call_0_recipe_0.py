import json, subprocess, time
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# Test the fixed s05 directly on one arm to confirm H-bonds detected
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV {Py} -c \"import re;s=open('code/s05_interface_chem.py').read();s=s.replace('for arm in man[\\\"arms\\\"]:','for arm in [\\\"CTRL-REF\\\",\\\"CTRL-MUT1\\\"]:');exec(s)\""], capture_output=True, text=True, timeout=600)
print("s05 test EXIT", r.returncode); print(r.stdout[-400:]); print("ERR", r.stderr[-500:])
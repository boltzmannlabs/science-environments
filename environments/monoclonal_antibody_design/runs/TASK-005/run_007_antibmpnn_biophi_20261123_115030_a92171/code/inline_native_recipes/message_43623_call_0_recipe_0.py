import zipfile, json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
dst = ROOT/"raw/tc01/CTRL-MUT1"; dst.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile("/home/boltzmann10/.sci/workspace/outputs/output-11.zip") as zf:
    zf.extractall(dst)
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python code/s04_afm_analyze.py raw/tc01/CTRL-MUT1 raw/tc01/CTRL-MUT1/mut1_analysis.json"], capture_output=True, text=True)
print("EXIT", r.returncode); print(r.stdout[-400:]); print("ERR", r.stderr[-300:])
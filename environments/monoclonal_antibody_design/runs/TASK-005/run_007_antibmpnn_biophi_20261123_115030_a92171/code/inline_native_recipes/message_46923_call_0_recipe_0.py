import subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python code/s11_bundle.py"], capture_output=True, text=True, timeout=300)
print("s11 EXIT", r.returncode); print(r.stdout[-500:]); print("ERR", r.stderr[-600:])
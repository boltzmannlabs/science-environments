import subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
# 1) Blocking fix: germline V-gene identity via abnumber-equivalent? anarcii has no germline DB. Check available: IgBlast? abnumber gone. Try anarcii with scheme + germline output? anarcii --help
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH /home/boltzmann10/anaconda3/bin/anarcii --help 2>&1 | head -30"], capture_output=True, text=True)
print(r.stdout)
# check for igblast/abnumber anywhere
r2 = subprocess.run(["/bin/bash","-c","ls /home/boltzmann10/anaconda3/bin | grep -i -E 'igblast|abnum|germline' ; ls /home/boltzmann10/anaconda3/envs/*/bin 2>/dev/null | grep -i -E 'igblast|abnumber' | head"], capture_output=True, text=True)
print("tools:", r2.stdout or "none")
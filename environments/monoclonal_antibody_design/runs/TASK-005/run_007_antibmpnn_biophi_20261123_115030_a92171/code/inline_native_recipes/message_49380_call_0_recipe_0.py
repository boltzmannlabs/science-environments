import subprocess, json
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
seqs = json.load(open(ROOT/"raw/seqq_v3/arm_sequences.json"))
# ANARCI 1.b CLI check
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH /home/boltzmann10/anaconda3/bin/ANARCI -h 2>&1 | head -20"], capture_output=True, text=True)
print(r.stdout)
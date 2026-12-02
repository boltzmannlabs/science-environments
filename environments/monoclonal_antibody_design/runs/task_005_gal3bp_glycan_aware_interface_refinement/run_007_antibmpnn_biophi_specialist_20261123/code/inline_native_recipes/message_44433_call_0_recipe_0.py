import zipfile, json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
dst = ROOT/"raw/tc01/G3BP-F1-34"; dst.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile("/home/boltzmann10/.sci/workspace/outputs/output-15.zip") as zf: zf.extractall(dst)
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python code/s04_afm_analyze.py raw/tc01/G3BP-F1-34 raw/tc01/G3BP-F1-34/G3BP-F1-34_analysis.json"], capture_output=True, text=True)
print("G3BP-F1-34 EXIT", r.returncode, r.stdout.strip()[:220], r.stderr.strip()[:150])
inputs = json.load(open(ROOT/"raw/tc01/tc01_remaining_inputs.json"))["inputs"]
Path("/tmp/tc01_next.txt").write_text(inputs["G3BP-F1-37"])
print(inputs["G3BP-F1-37"])
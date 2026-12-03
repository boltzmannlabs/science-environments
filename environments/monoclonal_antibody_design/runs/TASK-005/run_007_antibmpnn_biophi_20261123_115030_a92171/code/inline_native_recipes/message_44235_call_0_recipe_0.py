import zipfile, json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
def arm_bundle(arm, zpath):
    dst = ROOT/f"raw/tc01/{arm}"; dst.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zpath) as zf: zf.extractall(dst)
    r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python code/s04_afm_analyze.py raw/tc01/{arm} raw/tc01/{arm}/{arm}_analysis.json"], capture_output=True, text=True)
    print(arm, "EXIT", r.returncode, r.stdout.strip()[:220], r.stderr.strip()[:150])
arm_bundle("G3BP-F1-33", "/home/boltzmann10/.sci/workspace/outputs/output-14.zip")
inputs = json.load(open(ROOT/"raw/tc01/tc01_remaining_inputs.json"))["inputs"]
Path("/tmp/tc01_next.txt").write_text(inputs["G3BP-F1-34"])
print("G3BP-F1-34:", inputs["G3BP-F1-34"])
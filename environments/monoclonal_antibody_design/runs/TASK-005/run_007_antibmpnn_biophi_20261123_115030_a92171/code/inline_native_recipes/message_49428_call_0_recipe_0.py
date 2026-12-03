import subprocess, json, re
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
# get real prodigy version from pip
env = {k: v for k, v in __import__("os").environ.items() if k not in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV")}
r = subprocess.run(["/home/boltzmann10/anaconda3/bin/pip", "show", "prodigy"], capture_output=True, text=True, env=env)
m = re.search(r"Version: (.+)", r.stdout)
ver = f"prodigy {m.group(1).strip()} (pip, anaconda base)" if m else "pip metadata unavailable; local CLI (anaconda base)"
json.dump({"version": ver, "raw": r.stdout[:200]}, open(ROOT/"raw/tc05_v3/prodigy_version.json","w"))
print("version:", ver)
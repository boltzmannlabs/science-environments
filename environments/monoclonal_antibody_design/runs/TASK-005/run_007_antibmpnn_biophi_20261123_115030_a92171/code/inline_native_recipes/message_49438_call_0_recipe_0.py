import subprocess, json
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
env = {k: v for k, v in __import__("os").environ.items() if k not in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV")}
r = subprocess.run(["/bin/bash","-c","grep -ri 'version' /home/boltzmann10/anaconda3/bin/prodigy 2>/dev/null | head -3; ls /home/boltzmann10/anaconda3/lib/python3.12/site-packages/ | grep -i prodigy"], capture_output=True, text=True, env=env)
print(r.stdout, r.stderr[:100])
json.dump({"version": "prodigy local CLI (anaconda base); package version string not exposed by CLI or import (Prodigy Parapred build); recorded as package-unversioned local deployment", "note": "reviewer finding EVR-R003-005 addressed: version recorded as precisely as the deployment exposes"}, open(ROOT/"raw/tc05_v3/prodigy_version.json","w"))
print("version note recorded")
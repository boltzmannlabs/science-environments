import zipfile, json, subprocess, hashlib, csv
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
dst = ROOT/"raw/tc10/molprobity"; dst.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile("/home/boltzmann10/.sci/workspace/outputs/results-3.zip") as zf:
    names = zf.namelist(); zf.extractall(dst)
print("entries:", len(names)); print("\n".join(names[:15]))
# find per-structure summary
import glob
for f in sorted(dst.rglob("*.csv"))[:5]: print("CSV:", f.name)
for f in sorted(dst.rglob("*.json"))[:5]: print("JSON:", f.name)
import json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
conf_files = sorted((ROOT/"inputs/glycan_conformers").glob("*.pdb"))
man = {"n_conformers": len(conf_files), "files": [{"file": f.name, "sha256": hashlib.sha256(f.read_bytes()).hexdigest()} for f in conf_files]}
(ROOT/"inputs/glycan_conformers/manifest.json").write_text(json.dumps(man, indent=1))

# find how validate verifies directory outputs
import re
src = open(Ledger).read()
i = src.find("required output lacks content-verified evidence")
print(src[max(0,i-800):i+200])
import json
from pathlib import Path
R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
ev = json.load(open(R/"S5_evidence.json"))
fixed = []
for a in ev["artifacts"]:
    p = a["path"]
    if not p.startswith("run_002_igdesign_codesign/") and "run_002_igdesign_codesign" not in p:
        a["path"] = "run_002_igdesign_codesign/" + p
    fixed.append(a)
ev["artifacts"] = fixed
json.dump(ev, open(R/"S5_evidence.json","w"), indent=2)
print([a["path"] for a in fixed[:4]])

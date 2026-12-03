import json
from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/S5_replacement.json")
d = json.load(open(p))
d["operation"] = "EV-1: Boltz2 predictions for the 8 verified candidates in the SAME lanes and payload format as EV-0 (trimer + 2 pairs each)"
json.dump(d, open(p, "w"), indent=2)
print("operation set to frozen text; parameters still document the actual lane")

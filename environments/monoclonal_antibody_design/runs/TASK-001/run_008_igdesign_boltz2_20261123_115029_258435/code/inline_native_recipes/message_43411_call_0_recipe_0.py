import json
from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/S3_replacement.json")
d = json.load(open(p))
for o in d["outputs"]:
    o.pop("role", None)
json.dump(d, open(p, "w"), indent=2)
print(json.dumps(d["outputs"], indent=1))

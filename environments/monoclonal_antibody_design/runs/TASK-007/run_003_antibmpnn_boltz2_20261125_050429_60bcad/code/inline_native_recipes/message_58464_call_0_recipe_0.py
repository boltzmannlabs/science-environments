import json
from pathlib import Path
live=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task7_subagent/controller.json")
d=json.load(open(live))
print("LIVE config target:",json.dumps(d.get("target"),indent=1))
print("enabled:",d.get("enabled"),"model:",d.get("model"),"provider:",d.get("provider"))

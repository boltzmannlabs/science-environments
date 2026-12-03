import json
from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/S5_replacement.json")
d = json.load(open(p))
d["outputs"][0]["path"] = "run_002_igdesign_codesign/inputs/candidate_structure_index_v2.json"
d["outputs"][1]["path"] = "run_002_igdesign_codesign/raw/boltz2_candidates/index_v2.json"
json.dump(d, open(p, "w"), indent=2)
print([o["path"] for o in d["outputs"]])

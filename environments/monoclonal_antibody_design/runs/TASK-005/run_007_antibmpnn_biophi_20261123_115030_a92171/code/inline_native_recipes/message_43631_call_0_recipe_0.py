import json
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
inputs = json.load(open(ROOT/"raw/tc01/tc01_remaining_inputs.json"))["inputs"]
Path("/tmp/tc01_next.txt").write_text(inputs["G3BP-F1-02"])
print(inputs["G3BP-F1-02"][:70])
print("len ok:", len(inputs["G3BP-F1-02"])==797)
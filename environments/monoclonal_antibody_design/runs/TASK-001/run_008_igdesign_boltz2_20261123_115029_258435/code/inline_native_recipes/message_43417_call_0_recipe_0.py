import json, shutil, hashlib
from pathlib import Path
R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
src = R/"run_002_igdesign_codesign/inputs/ev0_gate_result.json"
dst = R/"run_002_igdesign_codesign/inputs/ev0_gate_result_v2.json"
shutil.copyfile(src, dst)
p = R/"S3_replacement.json"
d = json.load(open(p))
d["outputs"][1]["path"] = "run_002_igdesign_codesign/inputs/ev0_gate_result_v2.json"
json.dump(d, open(p, "w"), indent=2)
print("outputs:", [o["path"] for o in d["outputs"]])
print("v2 sha:", hashlib.sha256(dst.read_bytes()).hexdigest())

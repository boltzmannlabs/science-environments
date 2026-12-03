import json, hashlib
from pathlib import Path
R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
ev = json.load(open(R/"S3_evidence.json"))
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
p = "run_002_igdesign_codesign/inputs/ev0_gate_result_v2.json"
if not any(a["path"] == p for a in ev["artifacts"]):
    ev["artifacts"].append({"path": p, "sha256": sha(R/p)})
json.dump(ev, open(R/"S3_evidence.json","w"), indent=2)
print("artifact count:", len(ev["artifacts"]))

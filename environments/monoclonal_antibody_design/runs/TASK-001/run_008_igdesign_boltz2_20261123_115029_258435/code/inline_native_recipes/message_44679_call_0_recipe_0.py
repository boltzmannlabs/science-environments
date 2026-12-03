import json, hashlib
from pathlib import Path
R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
p = R/"review_receipt.json"
d = json.load(open(p))
def sha(rel): return hashlib.sha256((R/rel).read_bytes()).hexdigest()
d["artifacts"][0]["sha256"] = sha("run_002_igdesign_codesign/her2_results/report.md")
json.dump(d, open(p, "w"), indent=2)
print("report.md sha:", d["artifacts"][0]["sha256"])

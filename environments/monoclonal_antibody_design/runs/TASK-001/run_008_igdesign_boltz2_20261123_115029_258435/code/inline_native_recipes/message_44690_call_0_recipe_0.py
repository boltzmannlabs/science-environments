import json, shutil, hashlib
from pathlib import Path
TR = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent")
R = TR/"execution"
dst = R/"result_review"
dst.mkdir(exist_ok=True)
for name in ("monoclonal-evidence-reviewer-v2_result_review.json", "RR2_dispositions.md"):
    shutil.copy2(TR/"result_review"/name, dst/name)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
p = R/"review_receipt.json"
d = json.load(open(p))
d["artifacts"][1] = {"path": "result_review/monoclonal-evidence-reviewer-v2_result_review.json",
                      "sha256": sha(dst/"monoclonal-evidence-reviewer-v2_result_review.json")}
d.setdefault("artifacts", []).append({"path": "result_review/RR2_dispositions.md", "sha256": sha(dst/"RR2_dispositions.md")})
json.dump(d, open(p, "w"), indent=2)
print("receipt artifacts:", [(a["path"], a["sha256"][:12]) for a in d["artifacts"]])

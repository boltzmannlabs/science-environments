import json, hashlib
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
add=ROOT/"result_review/documentation_addendum.md"
print("addendum sha256:", sha(add))
rec={
 "worker":"monoclonal-evidence-reviewer-v2",
 "run_id":"sa-0-058e64cd",
 "native_run_id":"sa-0-058e64cd",
 "phase":"result_review",
 "verdict":"accept_with_notes",
 "plan_sha256":"ed50eac3bb637148c1f23841ed2ff0c2ad66e74ba36757298830c2d67be42d6a",
 "results_sha256":"d4737b1b318310a992feca99b3a076fbb64fa522b386d2c23432c1b38101f984",
 "unresolved_required":[],
 "artifacts":[
  {"path":"result_review/independent_review.md","sha256":sha(ROOT/"result_review/independent_review.md")},
  {"path":"result_review/independent_review.json","sha256":sha(ROOT/"result_review/independent_review.json")},
  {"path":"result_review/documentation_addendum.md","sha256":sha(add)}
 ]
}
p=ROOT/"review_receipt.json"
p.write_text(json.dumps(rec,indent=1)+"\n")
print(p, sha(p))

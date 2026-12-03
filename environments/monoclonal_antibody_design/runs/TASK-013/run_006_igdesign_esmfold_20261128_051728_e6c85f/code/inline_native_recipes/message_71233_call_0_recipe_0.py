import json
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
d=json.loads((RUN/"execution/final_result_review.json").read_text())
for f in d["findings"]:
    if f["finding_id"] in ("rr-evidence-008","rr-evidence-009"):
        print(f["finding_id"],":",f.get("claim")); print("  uncertainty:",f.get("uncertainty")); print("  next_action:",f.get("next_action"))

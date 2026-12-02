import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
from sci_tools import terminal
cc=json.loads(terminal(f"python3 {LED} --root {RUN} check-complete")["output"])
review={"worker":"monoclonal-evidence-reviewer-v2","run_id":"sa-0-d91a91f4","native_run_id":"sa-0-d91a91f4",
 "phase":"result_review","verdict":"accept_with_notes","started_at":1795874490.0888221,
 "plan_sha256":cc["plan_sha256"],"results_sha256":cc["results_sha256"],"unresolved_required":[],
 "artifacts":[
   {"path":"execution/repair_review_disposition_addendum.md","sha256":hashlib.sha256((RUN/"execution/repair_review_disposition_addendum.md").read_bytes()).hexdigest()},
   {"path":"execution/final_result_review.json","sha256":hashlib.sha256((RUN/"execution/final_result_review.json").read_bytes()).hexdigest()}],
 "notes":"Fresh post-validation result review via antibody-specialist-v2 -> coordinator -> monoclonal-evidence-reviewer-v2, leaf sa-0-d91a91f4, natively started 1795874490 after stage validation 1795874335. 9 findings verified; two documentation-only warnings closed by versioned addendum; no numeric change. Ledger rebuilt over unchanged scientific evidence with corrected antigen reaffirmation sa-0-41d1507e."}
(RUN/"execution/final_review_repair_receipt.json").write_text(json.dumps(review,indent=2))
r=terminal(f"python3 {LED} --root {RUN} record-review --file {RUN}/execution/final_review_repair_receipt.json 2>&1 | sed -n '1,8p'")
print("RECORD:",r["output"])
print("CHECK:",terminal(f"python3 {LED} --root {RUN} check-complete")["output"][:500])

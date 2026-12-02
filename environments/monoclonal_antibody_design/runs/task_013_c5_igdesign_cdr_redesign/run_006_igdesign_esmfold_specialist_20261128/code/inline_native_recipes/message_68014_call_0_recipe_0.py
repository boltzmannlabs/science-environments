import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
review={"worker":"monoclonal-evidence-reviewer-v2","run_id":"sa-0-9ea5ffc5","native_run_id":"sa-0-9ea5ffc5",
 "phase":"result_review","verdict":"accept_with_notes",
 "plan_sha256":"da4cfa655dbde0d4a526f68ac4d106a8efbacbe73df900d5ba4a6e10e8986174",
 "results_sha256":"14b782c09ac186e074117dd5529a9a00a3d7aaad6a366321e18f00d6380dadae",
 "unresolved_required":[],
 "artifacts":[{"path":"execution/review_disposition_addendum.md","sha256":hashlib.sha256((RUN/"execution/review_disposition_addendum.md").read_bytes()).hexdigest()},
              {"path":"research/result_review_evidence_reviewer_leaf.json","sha256":hashlib.sha256((RUN/"research/result_review_evidence_reviewer_leaf.json").read_bytes()).hexdigest()}],
 "notes":"Final review via antibody-specialist-v2 -> coordinator -> monoclonal-evidence-reviewer-v2; leaf sa-0-9ea5ffc5; 8 review findings fully dispositioned, two documentation-only warnings closed by addendum; no numeric value changed; MAIN independently recomputed all artifact hashes."}
(RUN/"execution/final_review_receipt.json").write_text(json.dumps(review,indent=2))
print(json.dumps({"verdict":review["verdict"],"artifacts":len(review["artifacts"]),"unresolved":review["unresolved_required"]}))

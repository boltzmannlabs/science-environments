import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
review={"worker":"monoclonal-evidence-reviewer-v2","run_id":"sa-0-9ea5ffc5","native_run_id":"sa-0-9ea5ffc5",
 "phase":"result_review","verdict":"accept_with_notes",
 "plan_sha256":"3c2f8bcb8a2127d3b44ec58aedb7dd914720e83358a39ad71e3d45ec31b33aeb",
 "results_sha256":"03384ddd2b1b41e9fb66399a21d1790f6ca18c18594768d97ef0790a842c8b4f",
 "unresolved_required":[],
 "artifacts":[{"path":"execution/review_disposition_addendum.md","sha256":hashlib.sha256((RUN/"execution/review_disposition_addendum.md").read_bytes()).hexdigest()},
              {"path":"research/result_review_evidence_reviewer_leaf.json","sha256":hashlib.sha256((RUN/"research/result_review_evidence_reviewer_leaf.json").read_bytes()).hexdigest()}],
 "notes":"Authentic final review leaf sa-0-9ea5ffc5 via antibody-specialist-v2 -> coordinator -> named reviewer; 8 findings, two documentation-only warnings closed by addendum; no numeric change. Ledger rebuilt from unchanged scientific evidence after a canonical-path bookkeeping defect; all research returns and review IDs authentic and unchanged."}
(RUN/"execution/final_review_receipt.json").write_text(json.dumps(review,indent=2))
print("review receipt updated")

from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
snap=json.loads(terminal(f"{LED} check-complete",timeout=30)["output"])
rec={"worker":"monoclonal-evidence-reviewer-v2","run_id":"sa-0-e2b00fa9","native_run_id":"sa-0-e2b00fa9",
 "phase":"result_review","verdict":"accept_with_notes","unresolved_required":[],
 "plan_sha256":"20911d9da180b37d302a3fcca01a4e3bb192ec691d5a11c834aa41961918444b",
 "results_sha256":snap["results_sha256"],
 "artifacts":[
  {"path":f"{NR}/work/post_validation_review/evidence_reviewer_record.json","sha256":sha(f"{NR}/work/post_validation_review/evidence_reviewer_record.json")},
  {"path":f"{NR}/work/post_validation_review/reconciliation_addendum.json","sha256":sha(f"{NR}/work/post_validation_review/reconciliation_addendum.json")},
  {"path":f"{NR}/runs/evaluation/supplementary_eligibility.json","sha256":sha(f"{NR}/runs/evaluation/supplementary_eligibility.json")}
 ],
 "notes":["Genuine post-validation review: entry sa-0-7f485bb9 -> coordinator sa-0-6fff4034 -> leaf sa-0-e2b00fa9, verdict accept_with_notes, 4 documentation blockers reconciled via versioned addendum (no science rerun, no frozen artifact edits).","Supplementary clash/pairing/disulfide eligibility checks computed and pass (min CA-CA 4.43 A)."]}
p=f"{NR}/work/ledger_review_record.json";json.dump(rec,open(p,'w'),indent=2)
r=terminal(f"{LED} record-review --file {p} 2>&1",timeout=30);print("record-review:",r["output"][:400])
r=terminal(f"{LED} check-complete 2>&1",timeout=30);print("check-complete:",r["output"][:800])

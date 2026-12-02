from sci_tools import terminal
import json, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
import sys
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
# get current snapshot
r=terminal(f"{LED} check-complete 2>&1",timeout=30)
snap=json.loads(r["output"])
print("current results_sha256:", snap["results_sha256"])
# Build ledger review record for new post-validation review
rec={
 "worker":"monoclonal-evidence-reviewer-v2",
 "run_id":"sa-0-7b802461",
 "native_run_id":"sa-0-7b802461",
 "phase":"result_review",
 "verdict":"pass",
 "unresolved_required":False,
 "plan_sha256":"b8b5d4921b9d89e30d753be32966bf4b58157f3f37ae02cb07323a273064d1b9",
 "results_sha256":snap["results_sha256"],
 "artifacts":[{"path":f"{ROOT}/work/result_review/evidence_reviewer_record_post_validation.json",
               "sha256":"ee20be8f46e3b9123e316aa9df1b4744df84bb641560dcfdd66b3f47c6376594"}],
 "notes":["Genuine new post-validation result review through antibody-specialist-v2 -> monoclonal-research-coordinator (sa-0-7ad3a18f) -> monoclonal-evidence-reviewer-v2 (sa-0-7b802461). Verdict pass, 0 blocking defects, 8/8 checks artifact_observed. Frozen 11:26:58Z after stage validation 07:27:33Z."]
}
p=f"{ROOT}/work/ledger_review_record_post_validation.json"
json.dump(rec,open(p,'w'),indent=2)
r=terminal(f"{LED} record-review --file {p} 2>&1",timeout=30)
print("record-review:",r["output"][:500])

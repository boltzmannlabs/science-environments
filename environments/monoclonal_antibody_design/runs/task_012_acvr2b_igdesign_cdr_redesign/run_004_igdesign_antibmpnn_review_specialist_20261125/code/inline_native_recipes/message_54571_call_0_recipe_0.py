import hashlib, json, subprocess
from sci_tools import terminal
base="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
p=base+"/acvr2b_results/REVIEW_ADDENDUM_v1.md"
sha=hashlib.sha256(open(p,'rb').read()).hexdigest()
# Write the full leaf review payload verbatim in ledger's expected shape
review={
 "schema_version":"2.0",
 "task_id":"task_012_acvr2b_igdesign_cdr_redesign",
 "phase":"result_review",
 "worker":"monoclonal-evidence-reviewer-v2",
 "run_id":"sa-0-c601af7b",
 "native_run_id":"sa-0-c601af7b",
 "parent_native_run_id":"sa-0-d102da6b",
 "specialist_run_id":"sa-0-dc6dcf69",
 "verdict":"accept_with_notes",
 "unresolved_required":[],
 "plan_sha256":"16bb2890f01bfcef9cca63b59612e30edd31342a380d870450f2dab6f31fcd9d",
 "results_sha256":"95f56577ef8a7b85d9cec9b0cfc7daf77b26a0afed34c0ed7a2d16719f99f02e",
 "artifacts":[{"path":"acvr2b_results/REVIEW_ADDENDUM_v1.md","sha256":sha}],
 "checks":[
  {"finding_id":"result_review-CHK1","verdict":"pass"},
  {"finding_id":"result_review-CHK2","verdict":"concern","closed_by":"REVIEW_ADDENDUM_v1.md crosswalk"},
  {"finding_id":"result_review-CHK3","verdict":"pass"},
  {"finding_id":"result_review-CHK4","verdict":"pass"},
  {"finding_id":"result_review-CHK5","verdict":"concern","closed_by":"REVIEW_ADDENDUM_v1.md field attribution"},
  {"finding_id":"result_review-CHK6","verdict":"pass"},
  {"finding_id":"result_review-CHK7","verdict":"pass"},
  {"finding_id":"result_review-CHK8","verdict":"concern","closed_by":"REVIEW_ADDENDUM_v1.md"}
 ],
 "notes":"5 pass, 3 traceability concerns (CHK2 candidate-ID +88 crosswalk; CHK5 shortlist-file field attribution; CHK8 inherits both). No numeric/error defect, no affinity claim, all controls pass (native Fv 0.2644 A). Concerns documented in REVIEW_ADDENDUM_v1.md without changing validated files."
}
rf=base+"/research/records/result_review_final.json"
open(rf,"w").write(json.dumps(review,indent=2)+"\n")
p=subprocess.run(["python3",LED,"--root",base,"record-review","--file",rf],capture_output=True,text=True)
print("record-review rc",p.returncode,"out",p.stdout.strip(),"err",p.stderr.strip()[:300])
p=subprocess.run(["python3",LED,"--root",base,"check-complete"],capture_output=True,text=True)
print("check-complete:",p.stdout.strip())

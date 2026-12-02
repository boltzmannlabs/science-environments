from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
snap=json.loads(terminal(f"{LED} check-complete",timeout=30)["output"])
sp=f"{RR}/work/recovery_result_review/evidence_reviewer_record_schema_valid.json"
rec={"worker":"monoclonal-evidence-reviewer-v2","run_id":"sa-0-734ec22c","native_run_id":"sa-0-734ec22c",
 "phase":"result_review","verdict":"accept_with_notes","unresolved_required":[],
 "plan_sha256":"7b89106889fd133b1bf5cbc5384055c5dfdded46e1ad87bf5bdda076de88913a",
 "results_sha256":snap["results_sha256"],
 "artifacts":[
  {"path":sp,"sha256":sha(sp)},
  {"path":f"{RR}/work/recovery_review_metadata_addendum.json","sha256":sha(f"{RR}/work/recovery_review_metadata_addendum.json")}
 ],
 "notes":["Schema-valid post-validation result-review chain: entry sa-0-9fe768e6 -> coordinator sa-0-fdae77d0 -> leaf sa-0-734ec22c (schema_valid=true, started 05:54:37Z after stage validation 05:36:40Z). Verdict accept_with_notes, six points pass.","Prior review chains sa-0-bae83969 (coordinator schema typo) preserved as historical; metadata warnings resolved by addendum; held arms WF-B/WF-C remain blocked."]}
p=f"{RR}/work/recovery_ledger_review_record_schema_valid.json"
json.dump(rec,open(p,'w'),indent=2)
r=terminal(f"{LED} record-review --file {p} 2>&1",timeout=30);print("record-review:",r["output"][:400])
r=terminal(f"/home/boltzmann10/anaconda3/bin/python {RR}/work/check_recovery_closure.py 2>&1",timeout=60);print(r["output"][:2500])

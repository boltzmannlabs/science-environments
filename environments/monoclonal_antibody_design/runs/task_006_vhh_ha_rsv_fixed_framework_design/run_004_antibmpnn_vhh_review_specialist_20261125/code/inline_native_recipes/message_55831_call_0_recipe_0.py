from sci_tools import terminal, write_file
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# Get current results_sha256
out=terminal(f'{PY} {LDG} --root {root} check-complete',timeout=60)
import json
chk=json.loads(out["output"])
print("results_sha256",chk["results_sha256"])
print("plan_sha256",chk["plan_sha256"])

# Build review record shape per ledger.record_review contract
review={
 "worker":"monoclonal-evidence-reviewer-v2",
 "run_id":"run_001_ppiflow_antibmpnn_boltz2",
 "native_run_id":"sa-0-ea07211d",
 "parent_native_run_id":"sa-0-b3311c3b",
 "phase":"result_review",
 "verdict":"accept_with_notes",
 "unresolved_required":False,
 "plan_sha256":chk["plan_sha256"],
 "results_sha256":chk["results_sha256"],
 "artifacts":[
   {"path":root+"/run_001_ppiflow_antibmpnn_boltz2/evaluation/result_review/evidence_reviewer_v2_record.json","sha256":"49cf827e5d9020ada65671423594c1542b41c70d17267005fdb9c31dd134f0eb"},
   {"path":root+"/run_001_ppiflow_antibmpnn_boltz2/evaluation/selection_rule_addendum.md","sha256":__import__("hashlib").sha256(open(root+"/run_001_ppiflow_antibmpnn_boltz2/evaluation/selection_rule_addendum.md","rb").read()).hexdigest()},
 ],
 "notes":"Independent hierarchy review (antibody-specialist-v2 sa-0-01e7dabf -> coordinator sa-0-b3311c3b -> leaf sa-0-ea07211d) passed with zero discrepancies across 6/7 scope items and one non-blocking warning (F1 tie convention), resolved by selection_rule_addendum.md without altering validated outputs. All 12 leaf artifact hashes independently verified by MAIN.",
}
path=root+"/.execution/final_review.json"
write_file(path,json.dumps(review,indent=2))
out=terminal(f'{PY} {LDG} --root {root} record-review --file {path}',timeout=120)
print("RECORD:",out["output"][:1500])

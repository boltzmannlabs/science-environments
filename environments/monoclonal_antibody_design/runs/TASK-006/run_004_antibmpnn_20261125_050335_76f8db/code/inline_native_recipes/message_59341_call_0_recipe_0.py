from sci_tools import terminal, write_file
import json, hashlib
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
chk=json.loads(terminal(f'{PY} {LDG} --root {root} check-complete',timeout=60)["output"])
run=root+"/run_001_ppiflow_antibmpnn_boltz2"
manifest={"task":"task_006_vhh_ha_rsv_fixed_framework_design","run_id":"run_001_ppiflow_antibmpnn_boltz2",
 "plan_sha256":chk["plan_sha256"],"results_sha256":chk["results_sha256"],
 "reason":"Fresh result review required because stage validation timestamps were refreshed during native-lineage repair; frozen scientific outputs and bundle bytes are unchanged.",
 "bundle_files":{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((__import__("pathlib").Path(run)/"bundle").iterdir()) if p.is_file()},
 "prior_review_leaf":"sa-0-ea07211d (accept_with_notes; F1 tie convention resolved by selection_rule_addendum.md)",
}
p=run+"/evaluation/review_manifest_v2.json"
write_file(p,json.dumps(manifest,indent=2))
print("manifest",p,"hash",hashlib.sha256(open(p,"rb").read()).hexdigest()[:16])

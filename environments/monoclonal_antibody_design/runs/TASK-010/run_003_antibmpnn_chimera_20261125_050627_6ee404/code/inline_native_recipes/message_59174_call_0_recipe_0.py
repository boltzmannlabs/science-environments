from sci_tools import terminal
import json
# Read latest controller observation (last line of checks.jsonl is huge; use latest.json)
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/monitor/latest.json"
d=json.load(open(p))
print("keys:", list(d.keys()))
print("completion:", json.dumps(d.get("completion",{}), indent=2)[:1500])
print("action:", d.get("action"))
print("routes keys:", list(d.get("routing",{}).keys()))
print("missing_return_roles:", d.get("routing",{}).get("missing_return_roles"))
print("fully_returned_review_ids:", d.get("routing",{}).get("fully_returned_review_ids"))
print("delivered_run_ids:", d.get("routing",{}).get("delivered_run_ids"))

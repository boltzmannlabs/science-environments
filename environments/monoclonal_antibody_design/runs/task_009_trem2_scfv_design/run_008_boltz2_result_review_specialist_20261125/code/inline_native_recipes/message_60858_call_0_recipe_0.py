import json
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/execution/plan.json"
d=json.load(open(p))
for e in d["endpoints"]:
    print(e["id"],"definition?",bool(e.get("definition")),"control_id?",e.get("control_id"))

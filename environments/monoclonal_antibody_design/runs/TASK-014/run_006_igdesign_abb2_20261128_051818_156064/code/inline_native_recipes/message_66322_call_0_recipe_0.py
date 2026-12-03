import json
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/execution/frozen_plan.json"
d=json.load(open(p))
for s in d["stages"]:
    print(s["id"], "deps",s["depends_on"],"ins",[(i.get("from_stage"),i["path"].split("/")[-1]) for i in s["inputs"]])
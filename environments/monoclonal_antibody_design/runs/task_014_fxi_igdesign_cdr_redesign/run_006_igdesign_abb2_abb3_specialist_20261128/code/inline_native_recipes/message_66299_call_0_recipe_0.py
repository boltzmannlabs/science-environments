import json
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/execution/frozen_plan.json"
d=json.load(open(p))
for s in d["stages"]:
    miss=[k for k in ('id','workflow','operation','tool','version','parameters','inputs','depends_on','outputs','required_endpoints','kind') if k not in s]
    print(s.get("id"),"MISSING" if miss else "ok",miss)
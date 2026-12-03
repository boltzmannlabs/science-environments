import json
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/execution/frozen_plan.json"
d=json.load(open(p))
for s in d["stages"]:
    if s["workflow"]=="shared": s["workflow"]="WF-A"
json.dump(d,open(p,"w"),indent=1)
from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
o=terminal("python3 %s --root %s import-plan --file %s/execution/frozen_plan.json"%(L,R,R))
print("rc",o["exit_code"],o["output"][:4000],o.get("stderr","")[:1500])
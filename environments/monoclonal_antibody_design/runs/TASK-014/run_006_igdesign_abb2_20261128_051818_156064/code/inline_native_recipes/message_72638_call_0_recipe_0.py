from sci_tools import terminal
import json
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p=N+"/configs/phase_plan.json";d=json.load(open(p))
for e in d["endpoints"]:
    e["control_id"]="native_6hhc" if e["id"]=="EXP_GEOM_RMSD" else "native_control"
json.dump(d,open(p,"w"),indent=1)
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
o=terminal("python3 %s --root %s import-plan --file %s"%(L,N,p))
print("rc",o["exit_code"],o["output"][:1500],o.get("stderr","")[:600])
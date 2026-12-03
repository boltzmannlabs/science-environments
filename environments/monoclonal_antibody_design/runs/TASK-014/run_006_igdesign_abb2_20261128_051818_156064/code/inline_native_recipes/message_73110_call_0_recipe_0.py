from sci_tools import terminal
import json
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p=N+"/configs/corrected_plan.json";d=json.load(open(p))
a=next(s for s in d["stages"] if s["id"]=="C_ARM_A_REUSE");a["operation"]="reuse_armA_reselection_from_200_row_pools";a["version"]="armA-reuse-v2";a["parameters"]={"reuse":True,"source_rows":200,"selected":12}
b=next(s for s in d["stages"] if s["id"]=="C_ARM_B_REUSE");b["operation"]="reuse_armB_corrected_temperature_generation";b["version"]="armB-reuse-v2";b["parameters"]={"reuse":True,"draws":12,"distinct":9,"selected":8}
json.dump(d,open(p,"w"),indent=1)
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
o=terminal("python3 %s --root %s import-plan --file %s"%(L,N,p))
print("import",o["exit_code"],o["output"][:600],o.get("stderr","")[:300])
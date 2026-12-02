from sci_tools import terminal
import json,hashlib
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p=N+"/configs/corrected_plan.json";d=json.load(open(p))
# split design reuse into two stages, one per workflow
old=next(s for s in d["stages"] if s["id"]=="C_DESIGN_REUSE")
a=json.loads(json.dumps(old));a["id"]="C_ARM_A_REUSE";a["workflow"]="ALT_A_RESELECT";a["outputs"]=[{"path":"results/armA_selection.json"}]
b=json.loads(json.dumps(old));b["id"]="C_ARM_B_REUSE";b["workflow"]="ALT_B_PARENTAWARE";b["outputs"]=[{"path":"results/raw/armB_samples.csv"}]
d["stages"]=[s for s in d["stages"] if s["id"]!="C_DESIGN_REUSE"]+[a,b]
cb=next(s for s in d["stages"] if s["id"]=="C_BUNDLE_V2")
cb["depends_on"]=["C_ABB3_REUSE","C_ABB2_ADDENDUM","C_ARM_A_REUSE","C_ARM_B_REUSE"]
json.dump(d,open(p,"w"),indent=1)
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
o=terminal("python3 %s --root %s import-plan --file %s"%(L,N,p))
print("import",o["exit_code"],o["output"][:600],o.get("stderr","")[:300])
from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
print(terminal("cd %s && python3 src/code/armA_reselect.py"%N)["output"][:2000])
# create phase manifest for PH_PREP
import json,hashlib,os
m={"phase":"alternatives_20261128T170632Z","lineage":"sequential new experiment from run_001_subagent_20261128T051639Z",
 "control_checks_sha256":hashlib.sha256(open(N+"/src/results/control_checks.json",'rb').read()).hexdigest(),
 "inputs":{f:hashlib.sha256(open(N+"/src/inputs/"+f,'rb').read()).hexdigest() for f in os.listdir(N+"/src/inputs")}}
json.dump(m,open(N+"/src/inputs/phase_manifest.json","w"),indent=1)
print("manifest ready")
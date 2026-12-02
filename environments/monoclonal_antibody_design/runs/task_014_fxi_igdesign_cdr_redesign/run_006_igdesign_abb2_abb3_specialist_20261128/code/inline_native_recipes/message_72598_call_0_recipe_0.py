from sci_tools import terminal
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
src=json.load(open(R+"/results/scrmsd_abb3_local.json"))
import json
print("legacy scrmsd protocol keys",list(src["protocol"].keys()))
print(json.dumps(src["protocol"],indent=1)[:2500])
# check ABB2 local lead
import os
T15="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
for p2 in [T15+"/code/run_abb2_lib.py",T15+"/inputs/abb2_weights"]:
    print(os.path.exists(p2),p2)
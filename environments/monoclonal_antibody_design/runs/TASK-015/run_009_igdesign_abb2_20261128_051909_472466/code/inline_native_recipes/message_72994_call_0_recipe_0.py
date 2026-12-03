import json
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
amd=json.load(open(PHASE+'/research/amendment_E3_frozen.json'))
print(list(amd.keys()))
print('native keys',list(amd.get('native_control',{}).keys()))

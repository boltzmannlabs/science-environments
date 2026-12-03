import json
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
A=json.load(open(PHASE+'/results/il36r_results/raw/design_a_selected.json'))
for p in A[:6]:
    print(p['member_id'],'| cdrs:',list(p.get('cdrs',{}).keys()),'| origin',p['origin'])
print('...')
for p in A[-6:]: print(p['member_id'],'| cdrs:',list(p.get('cdrs',{}).keys()))

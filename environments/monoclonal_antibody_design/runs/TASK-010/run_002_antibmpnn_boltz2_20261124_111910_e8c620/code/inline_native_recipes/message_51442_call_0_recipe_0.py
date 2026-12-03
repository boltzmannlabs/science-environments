import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
plan=json.load(open(R+'/.execution/plan_v1.json'))
orig=[s for s in plan['stages'] if s['id']=='W1_S2_convert_validate'][0]
print('orig roles:', [o['role'] for o in orig['outputs']])
p=R+'/.execution/w1s2_replacement.json'
new=json.load(open(p))
print('new roles:', [o['role'] for o in new['outputs']])
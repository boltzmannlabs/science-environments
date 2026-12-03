import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/plan.json'
d=json.load(open(p))
for s in d['stages']:
 print(s['id'],'OUT',[a['path'] for a in s['outputs']])
 if s['id'] in ('A_SCORE','B_SCORE'):
  print(' IN',[(a['path'],a.get('from_stage')) for a in s['inputs']])

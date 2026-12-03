import json, pathlib
p=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/plan.json')
d=json.loads(p.read_text()); root=p.parent
seeds=d['frozen_decisions']['seeds']
for s in d['stages']:
 if s['id'] in ('A_SCORE','B_SCORE'):
  pre='wfA' if s['id']=='A_SCORE' else 'wfB'
  for a in s['inputs']:
   if a.get('from_stage'):
    n=int(a['from_stage'].split('_')[-1]); a['path']=str(root/'raw'/f'{pre}_seed_{seeds[n-1]}')
p.write_text(json.dumps(d,indent=2)+'\n')
print('fixed')

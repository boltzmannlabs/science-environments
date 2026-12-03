import json, pathlib
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
plan=json.loads((run/'plan.json').read_text())
for s in plan['stages']:
    if s['id'] not in ('A_SCORE','B_SCORE'): continue
    prefix='wfA' if s['id']=='A_SCORE' else 'wfB'
    out=[]
    for a in s['inputs']:
        if a.get('from_stage'):
            a['path']=str(run/'raw'/f'{prefix}_seed_{a["from_stage"].split("_")[-1]}')
        out.append(a)
    s['inputs']=out
(run/'plan.json').write_text(json.dumps(plan,indent=2)+'\n')
print('fixed')

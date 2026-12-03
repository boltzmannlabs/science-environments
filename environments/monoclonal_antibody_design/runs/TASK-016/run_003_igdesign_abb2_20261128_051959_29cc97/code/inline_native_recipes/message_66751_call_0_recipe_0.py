import json
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
d=json.load(open(f'{RUN}/inputs/execution_records/plan.json'))
prod={}
for s in d['stages']:
    for o in s['outputs']: prod[o['path']]=s['id']
print('producers:',prod)
for s in d['stages']:
    print('\n',s['id'],'deps',s['depends_on'])
    for a in s['inputs']:
        print('  ',a['path'],'from=',a.get('from_stage'),'in_prod=',a['path'] in prod, 'prod=',prod.get(a['path']))

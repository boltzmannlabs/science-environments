import sys, json
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
l=Ledger(RUN)
plan=json.load(open(f'{RUN}/inputs/execution_records/plan.json'))
ws={w['id'] for w in plan['workflows']}
prod={}
for s in plan['stages']:
    for o in s['outputs']: prod[o['path']]=s['id']
for s in plan['stages']:
    for a in s['inputs']:
        p=str(l.output_path(a['path']))
        if a.get('from_stage') and a['from_stage'] not in s['depends_on']:
            print('FAIL dep undeclared:',s['id'],a['path'],'from',a['from_stage'],'deps',s['depends_on'])
        if a.get('from_stage'):
            wanted=str(l.output_path(a['path']))
            outs={str(l.output_path(x['path'])) for x in next(z for z in plan['stages'] if z['id']==a['from_stage'])['outputs']}
            if wanted not in outs:
                print('FAIL not producer output:',s['id'],a['path'],'from',a['from_stage'],'producer outs',outs)

import json
from sci_tools import terminal, write_file
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
p=f'{RUN}/inputs/execution_records/plan.json'
d=json.load(open(p))
# map each output path to producer
prod={}
for s in d['stages']:
    for o in s['outputs']: prod[o['path']]=s['id']
for s in d['stages']:
    for a in s['inputs']:
        if a['path'] in prod and prod[a['path']] in s['depends_on']:
            a['from_stage']=prod[a['path']]
            a.pop('sha256',None)
write_file(p,json.dumps(d,indent=2))
r=terminal(f'python3 {LED} --root {RUN} import-plan --file {p}')
print(r['exit_code'],r['output'][:2500])

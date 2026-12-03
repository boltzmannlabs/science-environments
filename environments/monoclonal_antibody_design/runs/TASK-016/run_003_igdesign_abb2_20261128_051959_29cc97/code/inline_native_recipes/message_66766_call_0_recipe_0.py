import json,hashlib
from sci_tools import terminal, write_file
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
p=f'{RUN}/inputs/execution_records/plan.json'
d=json.load(open(p))
msh=hashlib.sha256(open(f'{RUN}/inputs/execution_records/stage_manifest.json','rb').read()).hexdigest()
# remove manifest from S0 outputs
for s in d['stages']:
    if s['id']=='S0_identity_freeze':
        s['outputs']=[o for o in s['outputs'] if not o['path'].endswith('stage_manifest.json')]
    for a in s['inputs']:
        if a['path'].endswith('stage_manifest.json'):
            a.pop('from_stage',None); a['sha256']=msh
write_file(p,json.dumps(d,indent=2))
r=terminal(f'python3 {LED} --root {RUN} import-plan --file {p}')
print(r['exit_code'],r['output'][:2500])

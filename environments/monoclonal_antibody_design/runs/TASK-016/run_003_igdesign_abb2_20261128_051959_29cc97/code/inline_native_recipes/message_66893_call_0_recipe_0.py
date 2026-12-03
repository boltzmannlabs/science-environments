import json,hashlib
from sci_tools import terminal, write_file
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=f'{RUN}/inputs/execution_records/plan.json'
d=json.load(open(p))
for s in d['stages']:
    if 'command' in s:
        s['command']=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python',str(f'{RUN}/code/stage_driver.py'),s['id']]
        s['cwd']='.'
write_file(p,json.dumps(d,indent=2))
# plan is frozen - cannot re-import. But commands are recorded in stages table spec; update via direct ledger sqlite? NO - must not edit state.
# Instead: schedule reads spec from ledger (frozen). The recorded command is wrong. Use replace-stage? Too heavy.
# Check: does schedule actually use spec['command']? Yes. We need correct commands in the ledger spec.
print('plan file updated but ledger spec is frozen; must handle via ledger API')
print('plan_sha256 now', hashlib.sha256(open(p,'rb').read()).hexdigest())

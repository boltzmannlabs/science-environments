import json,copy
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
d=json.load(open(f'{RUN}/inputs/execution_records/replacement_S1_generate_hcdr123_r1.json'))
ns=copy.deepcopy(d)
ns['id']='S1_generate_hcdr123_r2'
ns['outputs']=[{'path':o['path'].replace('_r1','_r2')} for o in ns['outputs']]
ns['parameters']['driver_revision']='manifest key corrected (decisions)'
f=f'{RUN}/inputs/execution_records/replacement_{ns["id"]}.json'
write_file(f,json.dumps(ns,indent=2))
r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage S1_generate_hcdr123_r1 --file {f} --reason "Observed startup KeyError before any model initialization or measurement; corrected manifest key in task-owned driver; versioned outputs, identical settings/budget/endpoints."')
print(r.get('exit_code'),r.get('output'))

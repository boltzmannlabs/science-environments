import json,copy
from sci_tools import terminal, write_file
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
print('reconcile:',terminal(f'python3 {LED} --root {RUN} reconcile')['output'][:200])
d=json.load(open(f'{RUN}/inputs/execution_records/replacement_S1_generate_hcdr123_r3.json'))
ns=copy.deepcopy(d); ns['id']='S1_generate_hcdr123_r4'
ns['outputs']=[{'path':o['path'].replace('_r3','_r4')} for o in ns['outputs']]
ns['parameters']['driver_revision']='SEQRES records added to prepared PDB; parser verified'
f=f'{RUN}/inputs/execution_records/replacement_{ns["id"]}.json'
write_file(f,json.dumps(ns,indent=2))
r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage S1_generate_hcdr123_r3 --file {f} --reason "Model loaded successfully but dataset parser required SEQRES records absent from Biopython-converted PDB; added verified SEQRES from pinned CIF, parser test passed; versioned outputs, identical settings/budget/endpoints."')
print(r.get('exit_code'),r.get('output'))

import json,hashlib
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
p=f'{RUN}/inputs/execution_records/replacement_S1_generate_hcdr123_r4.json'
d=json.load(open(p))
h=hashlib.sha256(open(f'{RUN}/inputs/5J13.pdb','rb').read()).hexdigest()
for a in d['inputs']:
    if a['path'].endswith('5J13.pdb'): a['sha256']=h
write_file(p,json.dumps(d,indent=2))
r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage S1_generate_hcdr123_r3 --file {p} --reason "SEQRES records added to prepared PDB; parser verified; hash updated; versioned outputs, identical settings."')
print(r.get('exit_code'),r.get('output'))

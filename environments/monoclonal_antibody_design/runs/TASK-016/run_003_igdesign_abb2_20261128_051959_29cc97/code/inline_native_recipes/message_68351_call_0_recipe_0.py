import json
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
import sqlite3
c=sqlite3.connect(f'{RUN}/.execution/ledger.sqlite3')
d=json.loads(c.execute("select spec from stages where id='S3_predictor_structures_r1'").fetchone()[0])
d['id']='S3_predictor_structures_r2'
d['inputs'][0]['path']=f'{RUN}/inputs/selected_fv_sequences.fasta'  # original declared path
d['outputs']=[{'path':o['path'].replace('_r1','_r2')} for o in d['outputs']]
d['parameters']['driver_revision']='provenance via original S2 declared output path'
f=f'{RUN}/inputs/execution_records/replacement_{d["id"]}.json'
write_file(f,json.dumps(d,indent=2))
print(terminal(f'python3 {LED} --root {RUN} block --stage S3_predictor_structures_r1 --reason "Input path did not match original declared producer output; no execution attempted."')['exit_code'])
r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage S3_predictor_structures_r1 --file {f} --reason "Correct input provenance to original declared output path; identical science."')
print(r.get('exit_code'),r.get('output'))

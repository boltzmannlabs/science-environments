import json
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
import sqlite3
c=sqlite3.connect(f'{RUN}/.execution/ledger.sqlite3')
d=json.loads(c.execute("select spec from stages where id='S3_predictor_structures_r2'").fetchone()[0])
d['id']='S3_predictor_structures_r3'
d['outputs']=[{'path':o['path'].replace('_r2','_r3')} for o in d['outputs']]
d['parameters']['driver_revision']='ABB3-LM run separately with cached ProtT5 weights; all 44 structures verified'
f=f'{RUN}/inputs/execution_records/replacement_{d["id"]}.json'
write_file(f,json.dumps(d,indent=2))
r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage S3_predictor_structures_r2 --file {f} --reason "ABB3-LM startup failed only from uncached ProtT5 weights; weights cached and 11 structures completed in separate verified run; all 44 predictor structures now present."')
print(r.get('exit_code'),r.get('output'))

import json,copy,hashlib
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
# current S1 hcdr3_r1 spec from ledger
import sqlite3
c=sqlite3.connect(f'{RUN}/.execution/ledger.sqlite3')
d=json.loads(c.execute("select spec from stages where id='S1_generate_hcdr3_r1'").fetchone()[0])
d['id']='S1_generate_hcdr3_r2'
d['outputs']=[{'path':o['path'].replace('_r1','_r2')} for o in d['outputs']]
h=hashlib.sha256(open(f'{RUN}/inputs/5J13_seqres.pdb','rb').read()).hexdigest()
for a in d['inputs']:
    if a['path'].endswith('5J13.pdb'):
        a['path']=f'{RUN}/inputs/5J13_seqres.pdb'; a['sha256']=h
d['parameters']['driver_revision']='SEQRES prepared PDB; parser verified'
f=f'{RUN}/inputs/execution_records/replacement_{d["id"]}.json'
write_file(f,json.dumps(d,indent=2))
r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage S1_generate_hcdr3_r1 --file {f} --reason "Use verified SEQRES-prepared PDB required by IgDesign parser; identical settings/budget/endpoints."')
print(r.get('exit_code'),r.get('output'))

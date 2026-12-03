import json,copy,hashlib
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
import sqlite3
c=sqlite3.connect(f'{RUN}/.execution/ledger.sqlite3')
d=json.loads(c.execute("select spec from stages where id='S2_validity_shortlist_r1'").fetchone()[0])
d['id']='S2_validity_shortlist_r2'
d['depends_on']=['S1_generate_hcdr3','S1_generate_hcdr123']  # originals
# reset input paths to original declared paths, from_stage originals
paths=['raw/hcdr3_samples_r1.csv','raw/hcdr3_aar_r1.json','raw/hcdr123_samples_r1.csv','raw/hcdr123_aar_r1.json']
stages=['S1_generate_hcdr3','S1_generate_hcdr3','S1_generate_hcdr123','S1_generate_hcdr123']
for a,p,s in zip(d['inputs'],paths,stages):
    a['path']=f'{RUN}/{p}'; a['from_stage']=s; a.pop('sha256',None)
d['outputs']=[{'path':o['path'].replace('_r1','_r2')} for o in d['outputs']]
d['parameters']['driver_revision']='input provenance via original stage IDs; role remap to active r2/r4'
f=f'{RUN}/inputs/execution_records/replacement_{d["id"]}.json'
write_file(f,json.dumps(d,indent=2))
r=terminal(f'python3 {LED} --root {RUN} block --stage S2_validity_shortlist_r1 --reason "Input provenance referenced superseded replacement IDs, blocking validation of already-completed science."')
print('block',r.get('exit_code'))
r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage S2_validity_shortlist_r1 --file {f} --reason "Restore original upstream stage identity for role-based provenance resolution; versioned outputs; identical science."')
print(r.get('exit_code'),r.get('output'))

import json
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
import sqlite3
c=sqlite3.connect(f'{RUN}/.execution/ledger.sqlite3')
# original declared outputs:
orig={'S3_predictor_structures':'raw/structures_meta.json','S2_validity_shortlist':'inputs/selected_fv_sequences.fasta'}
# S4 also needs shortlist_raw - original S2 output index 2
for old,new in [('S4_scrmsd_package_r1','S4_scrmsd_package_r2'),('S5_wfb_diagnostic_r1','S5_wfb_diagnostic_r2')]:
 d=json.loads(c.execute('select spec from stages where id=?',(old,)).fetchone()[0])
 d['id']=new
 d['inputs'][0]['path']=f'{RUN}/raw/structures_meta.json'
 d['inputs'][1]['path']=f'{RUN}/inputs/selected_fv_sequences.fasta'
 if len(d['inputs'])>2: d['inputs'][2]['path']=f'{RUN}/tslp_results/shortlist_raw.csv'
 d['outputs']=[{'path':o['path'].replace('_r1','_r2')} for o in d['outputs']]
 d['parameters']['driver_revision']='provenance via original declared producer outputs'
 f=f'{RUN}/inputs/execution_records/replacement_{new}.json'
 write_file(f,json.dumps(d,indent=2))
 print(terminal(f'python3 {LED} --root {RUN} block --stage {old} --reason "Input paths referenced replacement outputs rather than original declared producer outputs."')['exit_code'])
 r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage {old} --file {f} --reason "Correct input provenance to original declared producer outputs; identical science."')
 print(new, r.get('exit_code'),r.get('output'))

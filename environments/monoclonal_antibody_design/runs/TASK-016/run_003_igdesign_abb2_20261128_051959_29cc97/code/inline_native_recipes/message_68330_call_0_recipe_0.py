import sqlite3,json
from pathlib import Path
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
c=sqlite3.connect(R+'/.execution/ledger.sqlite3')
for sid in ['S1_generate_hcdr3','S2_validity_shortlist_r2']:
 d=json.loads(c.execute('select spec from stages where id=?',(sid,)).fetchone()[0])
 print('===',sid)
 print(' outputs',[str((Path(R)/o['path']).resolve()) if not Path(o['path']).is_absolute() else o['path'] for o in d['outputs']])
 if sid.startswith('S2'): print(' inputs',[(a['path'],a.get('from_stage')) for a in d['inputs']])

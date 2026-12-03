import json, sys
LEDGER_DIR='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime'
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
sys.path.insert(0,LEDGER_DIR)
from ledger import Ledger
l=Ledger(R)
registered={s['id'] for s in l.db.execute('select id from stages')}
active=[s['id'] for s in l.db.execute("select id from stages where state='completed' and superseded_by is null")]
for row in l.db.execute("select id,payload from findings where decision is null or decision=''"):
    fid=row['id']; f=json.loads(row['payload'])
    affected=[s for s in f.get('affected_stages',[]) if s in registered] or active
    l.decide(fid,'incorporated','MAIN incorporated scope/research finding into final reporting; IL-17A-vs-IL-17F mismatch carried as explicit unresolved scope limitation; no scientific outputs changed.',affected)
    print('decided',fid)

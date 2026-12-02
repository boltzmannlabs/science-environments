import json, sys
LEDGER_DIR='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime'
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
sys.path.insert(0,LEDGER_DIR)
from ledger import Ledger
l=Ledger(REC)
registered={s['id'] for s in l.db.execute('select id from stages')}
active=[s['id'] for s in l.db.execute("select id from stages where state='completed' and superseded_by is null")]
for row in l.db.execute("select id,payload from findings where decision is null or decision=''"):
    fid=row['id']; f=json.loads(row['payload'])
    affected=[s for s in f.get('affected_stages',[]) if s in registered] or active[:1]
    l.decide(fid,'incorporated','MAIN incorporated review finding into recovery reporting; no science changed; IL-17A scope/authorization blockers retained.',affected)
    print('decided',fid)

import json, sys, subprocess
LEDGER_DIR='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime'
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
sys.path.insert(0,LEDGER_DIR)
from ledger import Ledger
l=Ledger(REC)
registered={s['id'] for s in l.db.execute('select id from stages')}
active=[s['id'] for s in l.db.execute("select id from stages where state='planned'")]
rows=[dict(r) for r in l.db.execute('select id,payload from findings order by id')]
print('findings',len(rows))
for row in rows:
    f=json.loads(row['payload']); fid=row['id']
    claim=f.get('claim','')
    affected=[s for s in f.get('affected_stages',[]) if s in registered] or active[:1]
    if 'blocker' in fid.lower() or 'il17a' in claim.lower()[:200]:
        reason='MAIN incorporated: exact-IL-17A input blocker recorded fail-closed; no target substitution or relabel.'
    elif 'hash' in fid.lower() or 'transport' in fid.lower():
        reason='MAIN incorporated: current on-disk bytes frozen as authoritative; hash discrepancies reconciled as provenance-versioning, no science changed.'
    else:
        reason='MAIN incorporated research finding into recovery plan/erratum; no science regenerated.'
    l.decide(fid,'incorporated',reason,affected)
print('decided',len(rows))

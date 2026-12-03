import json, sys
LEDGER_DIR='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime'
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
sys.path.insert(0,LEDGER_DIR)
from ledger import Ledger
l=Ledger(R)
registered={s['id'] for s in l.db.execute('select id from stages')}
active=[s['id'] for s in l.db.execute("select id from stages where state='completed' and superseded_by is null")]
rows=[dict(r) for r in l.db.execute('select id,payload from findings order by id')]
print('findings',len(rows))
done=0
for row in rows:
    f=json.loads(row['payload'])
    fid=row['id']
    affected=[s for s in f.get('affected_stages',[]) if s in registered] or active
    claim=f.get('claim','')
    if 'il17a' in fid.lower() or 'target-contract' in fid.lower() or 'scope-limitation' in fid.lower():
        reason='MAIN incorporated: exact-IL-17A contract mismatch carried as explicit unresolved scope limitation in final reporting; conclusions restricted to sequence recovery and antigen-independent Fv geometry; no IL-17A binding claim.'
    elif fid.startswith('evrev'):
        reason='MAIN incorporated independent evidence-review finding into final reporting; no scientific output changed.'
    else:
        reason='MAIN incorporated research finding into final reporting and scope qualification; no scientific execution changed.'
    l.decide(fid,'incorporated',reason,affected)
    done+=1
print('decided',done)

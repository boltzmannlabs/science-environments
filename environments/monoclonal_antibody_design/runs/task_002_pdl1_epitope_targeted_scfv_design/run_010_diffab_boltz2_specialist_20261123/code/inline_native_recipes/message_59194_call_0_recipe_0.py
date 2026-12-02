import sys, json, sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/implementation_backups/controller_resource_wake_20261121T083250Z')
import controller as C
home=Path('/home/boltzmann10/.sci')
db=sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True); db.row_factory=sqlite3.Row
MAIN='20261123_115030_1fa275'
# full native family: all sa- runs whose root traces to any session in the MAIN family
records=[]
for p in sorted((home/'subagent-runs').glob('sa-*.json')):
    try: d=json.loads(p.read_text()); records.append(d)
    except Exception: pass
# find all session_ids referenced
root_runs={d['run_id'] for d in records if d.get('parent_session_id')==MAIN}
roots=set()
for d in records:
    if d.get('parent_session_id')==MAIN or d.get('root_run_id') in root_runs:
        roots.add(d['run_id'])
fam=[d for d in records if d.get('root_run_id') in roots or d['run_id'] in roots]
print('=== full native family (%d) ==='%len(fam))
for d in sorted(fam,key=lambda x:x.get('started_at') or 0):
    print(f"  {d['run_id']:16} {d.get('specialist'):36} status={d.get('status'):10} root={d.get('root_run_id'):16} parent={d.get('parent_run_id'):16} psid={d.get('parent_session_id')} started={d.get('started_at')}")
# all distinct parent_session_ids in family
print('=== parent sessions in family ===', sorted({d.get('parent_session_id') for d in fam}))

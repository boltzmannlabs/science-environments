import json
from pathlib import Path
home=Path('/home/boltzmann10/.sci')
records=[]
for p in sorted((home/'subagent-runs').glob('sa-*.json')):
    try: records.append(json.loads(p.read_text()))
    except Exception: pass
MAIN='20261123_115030_1fa275'
root_runs={d['run_id'] for d in records if d.get('parent_session_id')==MAIN}
roots=set()
for d in records:
    if d.get('parent_session_id')==MAIN or d.get('root_run_id') in root_runs: roots.add(d['run_id'])
fam=[d for d in records if d.get('root_run_id') in roots or d['run_id'] in roots]
print('=== full native family (%d) ==='%len(fam))
for d in sorted(fam,key=lambda x:str(x.get('started_at'))):
    print('  {:16} {:36} status={:10} root={:16} parent={:16} psid={} started={}'.format(
        str(d['run_id']),str(d.get('specialist')),str(d.get('status')),
        str(d.get('root_run_id')),str(d.get('parent_run_id')),str(d.get('parent_session_id')),str(d.get('started_at'))))
print('=== parent sessions in family ===', sorted({str(d.get('parent_session_id')) for d in fam}))

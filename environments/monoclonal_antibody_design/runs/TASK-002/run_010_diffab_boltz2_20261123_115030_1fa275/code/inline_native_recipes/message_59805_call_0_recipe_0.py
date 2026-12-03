import json
from pathlib import Path
h=Path('/home/boltzmann10/.sci/subagent-runs')
for rid in ['sa-0-1d99ca1f','sa-0-b3011445','sa-0-b4dae9d9','sa-1-b54008b4','sa-2-164c0eab']:
    p=h/(rid+'.json')
    if p.exists():
        d=json.loads(p.read_text())
        print(rid,'|',d.get('specialist'),'|',d.get('status'),'| parent_run',d.get('parent_run_id'),'| psid',d.get('parent_session_id'),'| root',d.get('root_run_id'))
    else: print(rid,'MISSING run record')

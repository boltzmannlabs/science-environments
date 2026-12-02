from pathlib import Path
import json
d=Path('/home/boltzmann10/.sci/subagent-runs')
for uid in ['sa-0-3f434a61','sa-0-b204681d','sa-0-a2c9c2b6','sa-0-b73c8821','sa-0-b8e53e84']:
    j=json.loads((d/f'{uid}.json').read_text())
    print(f"\n=== {uid} {j.get('specialist')} status={j.get('status')} ===")
    r=j.get('result')
    if isinstance(r,dict):
        print('  summary (first 600):',str(r.get('summary',''))[:600])

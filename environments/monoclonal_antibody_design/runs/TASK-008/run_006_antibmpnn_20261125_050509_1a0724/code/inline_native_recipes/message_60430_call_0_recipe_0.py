from sci_tools import terminal
import json
from pathlib import Path
# find native subagent runs for the research leaves and review
d=Path('/home/boltzmann10/.sci/subagent-runs')
ids=['sa-0-cfed6fe3','sa-1-28affcf1','sa-2-936788c5','sa-0-a87d789d','sa-0-38cbb56c','sa-0-b8e53e84','sa-0-a2c9c2b6','sa-0-b73c8821']
out=terminal(f"ls {d}/sa-*.json 2>/dev/null | wc -l")
print('total subagent run files:',out['output'].strip())
for uid in ids:
    p=d/f'{uid}.json'
    if p.exists():
        j=json.loads(p.read_text())
        print(uid,'status=',j.get('status'),'specialist=',j.get('specialist'),'parent=',j.get('parent_run_id'),'root=',j.get('root_run_id'),'exit=',j.get('exit_reason'))
    else:
        print(uid,'NOT FOUND')

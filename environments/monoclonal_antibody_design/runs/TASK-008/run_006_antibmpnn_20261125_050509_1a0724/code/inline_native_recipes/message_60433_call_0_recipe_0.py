from sci_tools import terminal
import json
from pathlib import Path
# coordinator runs
d=Path('/home/boltzmann10/.sci/subagent-runs')
for uid in ['sa-0-3f434a61','sa-0-b204681d']:
    p=d/f'{uid}.json'
    if p.exists():
        j=json.loads(p.read_text())
        print(uid,'status=',j.get('status'),'specialist=',j.get('specialist'),'children=',[c.get('run_id') if isinstance(c,dict) else c for c in j.get('children',[])][:10])
        print('  keys:',list(j.keys())[:25])
# controller config task8
cc=Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task8_subagent/controller.json')
print('\n=== controller config exists:',cc.exists())
if cc.exists():
    j=json.loads(cc.read_text())
    print('enabled:',j.get('enabled'))
    print('known_session_ids:',j.get('target',{}).get('known_session_ids'))
    print('top keys:',list(j.keys()))

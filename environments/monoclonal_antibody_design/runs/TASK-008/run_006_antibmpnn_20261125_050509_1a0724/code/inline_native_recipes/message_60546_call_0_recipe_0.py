from sci_tools import terminal
import json
from pathlib import Path
d=Path('/home/boltzmann10/.sci/subagent-runs')
ids=['sa-0-cfed6fe3','sa-1-28affcf1','sa-2-936788c5','sa-0-a87d789d','sa-0-38cbb56c','sa-0-b8e53e84','sa-0-3f434a61','sa-0-b204681d','sa-0-a2c9c2b6','sa-0-b73c8821']
for uid in ids:
    j=json.loads((d/f'{uid}.json').read_text())
    print(uid,'spec=',j.get('specialist'),'started=',str(j.get('started_at'))[:19],'session=',j.get('session_id'),'parent_session=',j.get('parent_session_id'),'parent=',j.get('parent_run_id'))
    res=j.get('result')
    if res:
        print('   result type:',type(res).__name__, 'len:',len(str(res)))

import json
from pathlib import Path
F=Path('/home/boltzmann10/.sci/cache/delegation/live/deleg_ae0242e1/task-0.log')
lines=F.read_text().splitlines()
line=None
for l in lines:
    if l.startswith('12:43:08 result') and 'delegate_task ok 1866.5s' in l:
        line=l; break
print('found line len:', len(line) if line else None)
if line:
    prefix='12:43:08 result   | delegate_task ok 1866.5s: '
    assert line.startswith(prefix)
    raw=line[len(prefix):]
    env=json.loads(raw)
    print('envelope keys:', list(env.keys()))
    for item in env.get('results',[]):
        print('  task',item.get('task_index'),item.get('status'),'run_id:',item.get('run_id'),'len(summary):',len(item.get('summary','')))
    # print the run_ids claimed in summaries
    import re
    for item in env.get('results',[]):
        m=re.search(r'"native_run_id":\s*"(sa-[0-9]+-[0-9a-f]+)"', item.get('summary',''))
        print('   -> native_run_id in summary:', m.group(1) if m else None)

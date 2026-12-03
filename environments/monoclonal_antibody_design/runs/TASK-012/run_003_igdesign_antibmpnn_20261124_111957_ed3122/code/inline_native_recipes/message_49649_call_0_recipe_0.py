# find inputs with from_stage but whose stage isn't in depends_on
import json
plan=json.load(open('plan_run001_v1.json'))
byid={s['id']:s for s in plan['stages']}
for s in plan['stages']:
    for a in s['inputs']:
        fs=a.get('from_stage')
        if fs and fs not in s['depends_on']:
            print(s['id'],'input',a['path'],'from_stage',fs,'NOT in depends_on',s['depends_on'])

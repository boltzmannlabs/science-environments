import json
plan=json.load(open('plan_run001_v1.json'))
byid={s['id']:s for s in plan['stages']}
for s in plan['stages']:
    for a in s['inputs']:
        fs=a.get('from_stage')
        if not fs: continue
        outs={o['path'] for o in byid[fs]['outputs']}
        if a['path'] not in outs:
            print(s['id'],'->',a['path'],'from',fs,'producer outputs:',sorted(outs))

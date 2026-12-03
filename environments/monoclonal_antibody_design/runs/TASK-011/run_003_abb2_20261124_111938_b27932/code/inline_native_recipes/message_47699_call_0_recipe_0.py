import json
plan=json.load(open('.execution/plan.json'))
byid={s['id']:s for s in plan['stages']}
for s in plan['stages']:
    deps=set(s['depends_on'])
    for a in s['inputs']:
        fs=a.get('from_stage')
        if fs and fs not in deps:
            print("FIX", s['id'], "adding dep", fs)
            s['depends_on'].append(fs)
json.dump(plan, open('.execution/plan.json','w'), indent=1)

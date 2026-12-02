import json, hashlib, os
plan=json.load(open('.execution/plan.json'))
def sha(p):
    return hashlib.sha256(open(p,'rb').read()).hexdigest()
for s in plan['stages']:
    for a in s['inputs']:
        if 'sha256' not in a and 'from_stage' not in a:
            p = a['path'] if os.path.isabs(a['path']) else os.path.join('.', a['path'])
            a['sha256']=sha(p)
json.dump(plan, open('.execution/plan.json','w'), indent=1)
print("patched input hashes")

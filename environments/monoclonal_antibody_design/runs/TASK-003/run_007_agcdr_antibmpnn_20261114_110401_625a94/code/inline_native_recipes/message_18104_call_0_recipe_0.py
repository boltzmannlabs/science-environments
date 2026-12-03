import json
c = json.load(open('tool-contracts.v1.json'))
print(type(c), list(c.keys())[:20] if isinstance(c, dict) else len(c))
names = []
if isinstance(c, dict):
    for k, v in c.items():
        if isinstance(v, list):
            for t in v:
                if isinstance(t, dict) and 'name' in t: names.append(t['name'])
        elif isinstance(v, dict) and 'name' in v: names.append(v['name'])
print(names)

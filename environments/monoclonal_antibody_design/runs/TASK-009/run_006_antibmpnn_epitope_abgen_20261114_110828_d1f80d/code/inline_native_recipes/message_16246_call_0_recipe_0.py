import json
data = json.load(open('ggs_evaluations.json'))
for e in data:
    m = e.get('metric',{})
    md = e.get('metadata',{})
    val = e.get('value')
    print(f"slug={m.get('slug'):42s} value={str(val)[:160]}")
    for k in ('target','unit','valueType','type'):
        if k in e and e[k] not in (None,''):
            print(f"    {k}: {str(e[k])[:120]}")
    if md.get('target'): print("    md.target:", str(md['target'])[:160])

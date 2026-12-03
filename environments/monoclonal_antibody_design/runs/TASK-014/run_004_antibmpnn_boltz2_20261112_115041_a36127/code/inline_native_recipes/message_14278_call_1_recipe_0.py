import json
d = json.load(open('config/shared/definitions.schema.json'))
defs = d['$defs']
for n in ('epitopePolicy', 'targetConstruct'):
    print(f"=== {n} ===", json.dumps(defs[n])[:400])

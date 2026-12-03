import json
d = json.load(open('config/shared/definitions.schema.json'))
defs = d.get('$defs', d.get('definitions', {}))
print("definition names:", list(defs.keys()))
for name in ('target', 'evaluation', 'budget', 'constraints', 'objective', 'referenceAntibody'):
    if name in defs:
        print(f"\n=== {name} ===")
        print(json.dumps(defs[name], indent=None)[:1200])

import json
ps = json.load(open('config/shared/protocol.schema.json'))
print("required:", ps.get('required'))
props = ps.get('properties', {})
print("properties:", list(props.keys()))
print()
print("=== rule def ===")
defs = ps.get('$defs', ps.get('definitions', {}))
print("defs:", list(defs.keys()))
for name in ('rule', 'method'):
    if name in defs:
        print(f"--- {name} ---")
        print(json.dumps(defs[name])[:1500])

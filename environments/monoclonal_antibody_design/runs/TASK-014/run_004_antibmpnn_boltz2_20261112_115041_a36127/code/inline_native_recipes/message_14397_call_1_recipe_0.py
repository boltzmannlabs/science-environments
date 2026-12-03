import json
d = json.load(open('config/shared/definitions.schema.json'))
defs = d['$defs']
print("=== pairedRecord ===")
print(json.dumps(defs['pairedRecord'], indent=1)[:1200])
print("\n=== resources ===")
print(json.dumps(defs['resources'], indent=1)[:500])
print("\n=== identifier ===")
print(json.dumps(defs['identifier'], indent=1)[:600])

import json
d = json.load(open('config/shared/definitions.schema.json'))
defs = d['$defs']
for name in ('artifact', 'digest', 'evidenceArtifact', 'measurement', 'runProvenance'):
    print(f"=== {name} ===")
    print(json.dumps(defs[name])[:600])
    print()

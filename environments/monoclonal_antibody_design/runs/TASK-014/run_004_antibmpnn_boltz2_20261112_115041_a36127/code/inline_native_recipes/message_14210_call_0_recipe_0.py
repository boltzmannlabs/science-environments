import json
rs = json.load(open('config/monoclonal_reference/request.schema.json'))
print("TOP-LEVEL required:", rs.get('required'))
print("properties:", list(rs.get('properties', {}).keys()))
for k, v in rs.get('properties', {}).items():
    t = v.get('type', v.get('$ref', ''))
    print(f"  {k}: {t}")
mc = json.load(open('config/shared/metric-catalog.json'))
print("\nmetric-catalog keys:", list(mc.keys()) if isinstance(mc, dict) else 'list len ' + str(len(mc)))
mets = mc.get('metrics', mc if isinstance(mc, list) else [])
for m in mets:
    print(f"  {m.get('metric_id'):45s} group={m.get('group', m.get('evidence_group','?')):16s} scope={m.get('scope','?')}")

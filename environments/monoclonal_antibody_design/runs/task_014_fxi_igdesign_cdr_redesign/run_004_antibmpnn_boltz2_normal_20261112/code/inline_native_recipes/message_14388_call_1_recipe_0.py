import json
rs = json.load(open('config/monoclonal_reference/result.schema.json'))
print("required:", rs.get('required'))
props = rs.get('properties', {})
print("properties:", list(props))
print("\nrun_status:", json.dumps(props.get('run_status', {})))
rec = rs.get('$defs', {}).get('record') or rs.get('$defs', {})
print("\n$defs:", list(rs.get('$defs', {}).keys()))
for name, d in rs.get('$defs', {}).items():
    print(f"--- {name} required: {d.get('required')}")

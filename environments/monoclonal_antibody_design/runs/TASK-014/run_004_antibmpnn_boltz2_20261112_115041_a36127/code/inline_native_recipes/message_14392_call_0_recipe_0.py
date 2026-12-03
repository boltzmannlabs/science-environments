import json
rs = json.load(open('config/monoclonal_reference/result.schema.json'))
props = rs.get('properties', {})
for k in ('records', 'shortlist', 'assay_records', 'provenance', 'resources', 'stop_reason'):
    print(f"=== {k} ===")
    print(json.dumps(props.get(k), indent=0)[:700])
    print()

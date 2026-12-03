import json
mc = json.load(open('config/shared/metric-catalog.json'))
print("=== interpretation ===")
print(mc.get('interpretation', '')[:600])
print("\n=== noninterchangeable_endpoints ===")
print(json.dumps(mc.get('noninterchangeable_endpoints'), indent=1)[:800])
print("\n=== full entries for key metrics ===")
for m in mc['metrics']:
    if m['metric_id'] in ('paired_chain_integrity','framework_identity_fraction','plddt','iptm','prodigy_binding_energy','stabddg_delta_delta_g','aggregation_risk_score','solubility_prediction','expression_prediction','cdr_surface_hydrophobicity','cdr_positive_charge'):
        print(json.dumps(m, indent=1))

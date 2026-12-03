import json
c = json.load(open('tool-contracts.v1.json'))
t = c['tools']
for n in ['epitope_abgen', 'Antibody_Backbone_to_Sequence_Generation', 'Prodigy', 'ipsae-protein']:
    e = t[n]
    req = e['request_schema'].get('required', [])
    print(n, '| required:', req, '| execution_blocked:', e.get('execution_blocked'))
    if n == 'epitope_abgen':
        for k in ('mask_type','min_finite_coordinate_rate','allow_cpu','samples_per_task','max_tokens'):
            print('   ', k, e['request_schema']['properties'].get(k))
print('--- Prodigy full:')
print(json.dumps(t['Prodigy'], indent=1)[:1200])
print('--- ipsae full:')
print(json.dumps(t['ipsae-protein'], indent=1)[:1200])

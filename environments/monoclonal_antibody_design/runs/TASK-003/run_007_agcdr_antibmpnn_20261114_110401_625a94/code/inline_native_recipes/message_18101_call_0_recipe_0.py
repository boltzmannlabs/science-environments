import json
c = json.load(open('tool-contracts.v1.json'))
def show(name):
    for t in c.get('tools', c if isinstance(c, list) else []):
        if isinstance(t, dict) and t.get('name','').lower()==name.lower():
            print(json.dumps(t, indent=1)[:2500]); return
    print('not found:', name)
for n in ['epitope_abgen', 'Antibody_Backbone_to_Sequence_Generation', 'Prodigy', 'ipsae-protein']:
    show(n); print('='*40)

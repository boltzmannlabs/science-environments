import json
d = json.load(open("$TC"))
for t in d['tools']:
    if t.get('name') in ('Boltz2','AntiBMPNN','ipsae-protein','Prodigy','Antibody_Prediction','Antibody_Numbering','tm_align'):
        print("="*70)
        print(json.dumps(t, indent=1)[:2500])

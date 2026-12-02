import json
d=json.load(open('/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'))
for name in d['tools']:
    if 'oltz' in name and ('structure' in name.lower() or name=='Boltz-2' or 'Boltz2' in name):
        print(name)

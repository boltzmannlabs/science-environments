import json
p = '/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'
d = json.load(open(p))
t = d['tools']['Antibody_Numbering']
print(json.dumps(t, indent=1)[:3000])

import json
d=json.load(open('/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'))
t=d['tools']['AntiBMPNN']
print(json.dumps(t, indent=1)[:3500])

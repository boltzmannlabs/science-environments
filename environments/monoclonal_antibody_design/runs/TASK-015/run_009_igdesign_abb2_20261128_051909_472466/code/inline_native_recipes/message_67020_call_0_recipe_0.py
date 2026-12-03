import json
c=json.load(open('/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'))
for name in ['AntiBMPNN','Boltz2']:
    t=c['tools'].get(name) or c['tools'].get(name.lower())
    print('====',name,'====')
    print(json.dumps(t,indent=1)[:5000])

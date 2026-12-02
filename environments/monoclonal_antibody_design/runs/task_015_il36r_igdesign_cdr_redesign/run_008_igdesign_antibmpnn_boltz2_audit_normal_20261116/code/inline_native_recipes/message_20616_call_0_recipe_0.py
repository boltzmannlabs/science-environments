
import json
R = '/home/boltzmann10/.sci/installs/5e04752af021f2a7/environments/d45ec58e74ea41289508f20f0a4ae60d/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'
cat = json.load(open(R))
# Find boltz structure prediction job names
for name in sorted(cat['tools']):
    if 'boltz' in name.lower() or 'structure' in name.lower():
        print(name, '|', cat['tools'][name].get('description','')[:120])
print('---AntiBMPNN full---')
import pprint
t = cat['tools']['AntiBMPNN']
print(json.dumps(t, indent=1)[:3000])

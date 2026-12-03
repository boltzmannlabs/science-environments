
import json
R = '/home/boltzmann10/.sci/installs/5e04752af021f2a7/environments/d45ec58e74ea41289508f20f0a4ae60d/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'
cat = json.load(open(R))
t = cat['tools']['Boltz2']
print(json.dumps(t['request_schema'], indent=1)[:2500])
print('---limits---')
lim = json.load(open(R.replace('tool-contracts','input-limits'))) if False else None

import json
path = '/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'
with open(path) as f:
    data = json.load(f)
tools = data['tools']
ig = tools['igdesign']
print(json.dumps(ig, indent=2))

import json
p = "/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
data = json.load(open(p))
t = data["tools"]["igdesign"]
print(json.dumps(t, indent=2))

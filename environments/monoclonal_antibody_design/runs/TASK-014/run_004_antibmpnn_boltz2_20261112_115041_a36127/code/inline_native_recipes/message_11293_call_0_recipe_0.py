import json, re
p = "/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
data = json.load(open(p))
tools = data["tools"]
names = sorted(tools.keys())
print("total tools:", len(names))
# Print all tool names with module
for n in names:
    t = tools[n]
    mid = t.get("module_id")
    dn = t.get("display_name")
    print(f"{n} | {mid} | {dn}")

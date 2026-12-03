import json
p = "/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
data = json.load(open(p))
tools = data.get("tools", data)
# find Boltz2 entry
for k in tools:
    if "boltz" in k.lower():
        print("KEY:", k)
print()
b2 = tools.get("Boltz2") or tools.get("boltz2")
print(json.dumps(b2, indent=1)[:3000])

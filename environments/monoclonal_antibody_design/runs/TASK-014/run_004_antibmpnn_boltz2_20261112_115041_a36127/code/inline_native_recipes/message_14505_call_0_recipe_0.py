import json
p = "/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
c = json.load(open(p))
tools = c['tools']
for n in tools:
    if 'structure' in n.lower() or 'boltz' in n.lower():
        print(f"{n:50s} status={tools[n].get('status')}")

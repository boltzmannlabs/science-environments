import json
p = "/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
c = json.load(open(p))
tools = c['tools']
hits = [n for n in tools if any(k in n.lower() for k in ('propert', 'solubil', 'aggregat', 'express', 'developab', 'immunogen', 'polyreact', 'specific'))]
for n in sorted(hits):
    t = tools[n]
    print(f"{n:55s} module={t.get('module_id','')} status={t.get('status')}")

import json
p='/home/boltzmann10/.sci/skills/boltzmann-tools/references/tool-contracts.v1.json'
d=json.load(open(p))
mods={m['id']:m.get('display_name') for m in d['modules']}
tools=d['tools']
print("total tools:", len(tools))
import re
kw=re.compile(r'antibod|cdr|epitope|igg|scfv|vh|vl|paratope|binder', re.I)
for name,t in tools.items():
    desc=t.get('description','')
    if kw.search(name) or kw.search(desc):
        status=t.get('status', t.get('availability','?'))
        print(f"• {name} [{mods.get(t.get('module_id'),t.get('module_id'))}] status={status}")
        print(f"   {desc[:200]}")

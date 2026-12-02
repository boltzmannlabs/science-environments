import json, re
p='/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'
d=json.load(open(p))
mods={m['id']:m.get('display_name') for m in d['modules']}
tools=d['tools']
kw=re.compile(r'antibod|cdr|epitope|igg|paratope|boltz|iptm|ipsae|probity|ddg|numbering|align|tm-score|stability', re.I)
hits={}
for name,t in tools.items():
    desc=t.get('description','')
    if kw.search(name) or kw.search(desc):
        hits[name]=(mods.get(t.get('module_id'),'?'), desc[:250], t.get('status') or t.get('availability'))
for n,(m,desc,st) in hits.items():
    print(f"• {n} [{m}] {st}")
    print(f"  {desc}")
print("TOTAL relevant:", len(hits))

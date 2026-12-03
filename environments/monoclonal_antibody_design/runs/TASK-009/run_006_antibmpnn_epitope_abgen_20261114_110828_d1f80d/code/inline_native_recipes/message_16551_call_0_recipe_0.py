import json
d = json.load(open("$TC"))
print("top keys:", list(d.keys())[:10])
tools = d.get('tools', d)
if isinstance(tools, dict):
    names = list(tools.keys())
else:
    names = [t.get('name') for t in tools]
print("n tools:", len(names))
import re
for n in names:
    if re.search(r'boltz|antib|ipsae|prodigy|numbering|backbone|tm_align|mol_prob|mpnn|structure', str(n), re.I):
        print(" ", n)

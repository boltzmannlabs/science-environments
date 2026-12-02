import json
c = json.load(open('tool-contracts.v1.json'))
tools = c['tools']
print(type(tools))
if isinstance(tools, dict):
    ks = list(tools.keys())
    print(len(ks))
    print([k for k in ks if any(s in k.lower() for s in ['epitope','backbone','prodigy','ipsae'])])
    # show one entry structure
    k0 = [k for k in ks if 'epitope' in k.lower()]
    if k0: print(json.dumps(tools[k0[0]], indent=1)[:3000])

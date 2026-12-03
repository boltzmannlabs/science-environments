import json
d = json.load(open("$TC"))
tools = d['tools']
print(type(tools))
if isinstance(tools, dict):
    for k in ['Boltz2','AntiBMPNN']:
        print("="*70); print(k)
        print(json.dumps(tools[k], indent=1)[:2200])

import json
c = json.load(open('$TC'))
tools = c.get('tools', {})
print("total tools:", len(tools))
for name in tools:
    if 'stab' in name.lower() or 'ddg' in name.lower():
        print("=== $name" if False else f"=== {name} ===")
        print(json.dumps(tools[name], indent=1)[:2500])

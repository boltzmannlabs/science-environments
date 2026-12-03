import json
p = "/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/blotzmann-tools/references/tool-contracts.v1.json".replace("blotzmann", "boltzmann")
c = json.load(open(p))
t = c['tools']['Property_Prediction']
print("purpose:", t.get('purpose', t.get('description', ''))[:200])
print("required:", t.get('request_schema', {}).get('required'))
props = t.get('request_schema', {}).get('properties', {})
for k, v in props.items():
    print(f"  {k}: {str(v.get('description', ''))[:160]}")
    if 'enum' in v:
        print(f"     enum: {v['enum'][:20]}")

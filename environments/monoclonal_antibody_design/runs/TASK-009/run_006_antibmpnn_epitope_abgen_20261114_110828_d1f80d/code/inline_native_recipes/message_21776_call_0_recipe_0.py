import json
p = "/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
data = json.load(open(p))
tools = data.get("tools", data)
t = tools.get("AntiBMPNN") or [tools[k] for k in tools if k.lower()=="antibmpnn"][0]
print("fields:")
for f, spec in (t.get("request_schema") or {}).get("properties", {}).items():
    print(f"  {f}: type={spec.get('type')} input_kind={spec.get('x-input-kind')} default={spec.get('default')} required={'Y' if f in (t.get('request_schema') or {}).get('required', []) else 'n'}")
    d = spec.get('description', '')
    if d: print(f"      {d[:100]}")

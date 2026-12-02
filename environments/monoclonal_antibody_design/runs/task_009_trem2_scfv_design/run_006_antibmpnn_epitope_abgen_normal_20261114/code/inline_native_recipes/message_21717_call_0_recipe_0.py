import json
p = "/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
data = json.load(open(p))
tools = data.get("tools", data)
for k in tools:
    kl = k.lower()
    if "agcdr" in kl or "cdr" in kl:
        t = tools[k]
        print("=== ", k, "| job_name:", t.get("job_name"), "| status:", t.get("status"))
        print("   desc:", t.get("description", "")[:150])
        props = (t.get("request_schema") or {}).get("properties", {})
        for f, spec in props.items():
            print(f"   field {f}: {spec.get('type')} {spec.get('x-input-kind','')} {spec.get('description','')[:80]}")

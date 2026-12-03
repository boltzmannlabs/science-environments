
import json

path = "/home/boltzmann10/.sci/installs/5e04752af021f2a7/environments/14e2c11637734e08bbb7980fa72d40c4/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
with open(path) as f:
    data = json.load(f)

modules = {m["id"]: m for m in data.get("modules", [])}
tools = data.get("tools", {})
print("Total tools:", len(tools))
print("Total modules:", len(modules))
# Group by module, filter antibody/protein domains
for job, spec in tools.items():
    mid = spec.get("module_id")
    mod = modules.get(mid, {})
    desc = (spec.get("description") or "")[:100]
    print(f"{job} | {mod.get('title','?')} | {desc}")

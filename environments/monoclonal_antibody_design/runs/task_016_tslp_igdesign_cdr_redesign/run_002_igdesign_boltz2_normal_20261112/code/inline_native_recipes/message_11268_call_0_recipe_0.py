from sci_tools import terminal
import json

path = '/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'
with open(path) as f:
    data = json.load(f)

modules = {m['id']: m.get('display_name', m['id']) for m in data.get('modules', [])}
tools = data.get('tools', {})
print("Total tools:", len(tools))
for name, spec in sorted(tools.items()):
    mid = spec.get('module_id')
    desc = (spec.get('description') or '').replace('\n', ' ')[:90]
    status = spec.get('status', 'active')
    print(f"[{status}] {name} :: {modules.get(mid, mid)} :: {desc}")

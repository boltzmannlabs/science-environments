
import json
with open('/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json') as f:
    contracts = json.load(f)

tools = contracts['tools']
modules = {m['id']: m['display_name'] for m in contracts['modules']}
print(f"Total tools: {len(tools)}")
print()
# List all tools grouped by module
from collections import defaultdict
by_module = defaultdict(list)
for name, spec in tools.items():
    mid = spec.get('module_id', '?')
    status = spec.get('status', 'active')
    by_module[mid].append((name, status, spec.get('description', '')[:80]))

for mid, tlist in sorted(by_module.items()):
    print(f"=== {modules.get(mid, mid)} ===")
    for name, status, desc in tlist:
        print(f"  [{status}] {name}: {desc}")
    print()

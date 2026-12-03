
import json
with open('/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json') as f:
    contracts = json.load(f)

print("Top keys:", list(contracts.keys()))
tools = contracts['tools']
# Look at structure of one module and one tool
mods = contracts.get('modules', [])
if mods:
    print("Module keys:", list(mods[0].keys()))
print()
# list tool names and module_id
from collections import defaultdict
by_module = defaultdict(list)
for name, spec in tools.items():
    by_module[spec.get('module_id','?')].append(name)
for mid in sorted(by_module):
    print(f"--- {mid} ---")
    print(", ".join(sorted(by_module[mid])))
    print()

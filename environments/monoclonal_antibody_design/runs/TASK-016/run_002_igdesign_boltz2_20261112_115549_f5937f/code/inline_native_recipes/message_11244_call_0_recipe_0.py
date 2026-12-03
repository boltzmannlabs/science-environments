from sci_tools import read_file
import json

# Read tool contracts
r = read_file('/home/boltzmann10/.sci/plugins/boltzmann/references/tool-contracts.v1.json', limit=2000)
content = r['content']
# Strip line numbers
lines = []
for line in content.split('\n'):
    # format is 'LINE_NUM|CONTENT'
    idx = line.find('|')
    if idx >= 0:
        lines.append(line[idx+1:])
text = '\n'.join(lines)
data = json.loads(text)
modules = {m['id']: m.get('display_name', m['id']) for m in data.get('modules', [])}
tools = data.get('tools', {})
print("Modules:", modules)
print("\nTotal tools:", len(tools))
# List tools with their module and a short description
for name, spec in tools.items():
    mid = spec.get('module_id')
    desc = (spec.get('description') or '')[:100]
    status = spec.get('status', 'unknown')
    print(f"[{status}] {name} ({modules.get(mid, mid)}): {desc}")

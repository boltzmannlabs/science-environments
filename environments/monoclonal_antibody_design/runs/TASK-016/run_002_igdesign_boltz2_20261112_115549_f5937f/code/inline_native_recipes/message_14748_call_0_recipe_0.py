import json
from pathlib import Path

raw = Path('/home/boltzmann10/.sci/cache/spillover/call_-7078825081333347650.txt').read_text()
data = json.loads(json.loads(raw)['content'])
tools = data['tools']

for name in ['igdesign', 'AntiBMPNN', 'agcdr_diff', 'epitope_abgen', 'Boltz2', 'Antibody_Prediction', 'stability-binding-ddg']:
    t = tools.get(name)
    if not t:
        print(f"{name}: NOT FOUND"); continue
    desc = t.get('description', '')[:180].replace('\n',' ')
    print(f"== {name} ==\n  module: {t.get('module_id')}\n  desc: {desc}")
    schema = t.get('request_schema') or t.get('schema') or {}
    props = schema.get('properties', {}) if isinstance(schema, dict) else {}
    print(f"  fields: {list(props)[:12]}\n")

import json
d=json.load(open('tool_catalog.main_session.json'))
print("tool record keys:", list(d['tools'][0].keys()))
for t in d['tools']:
    n = t.get('tool') or t.get('id') or t.get('function',{}).get('name')
    print(' -', n, '| deferred:', t.get('deferred'), '| keys:', [k for k in t if k not in ('schema','request_schema')])
print()
b=json.load(open('tool_catalog.boltzmann.json'))
tools=b['catalog']['tools']
print("Boltzmann catalog tool count:", len(tools))
for name in sorted(tools):
    t=tools[name]
    st = t.get('status') or t.get('state') or t.get('availability')
    print(' -', name, '|', st, '|', (t.get('description') or '')[:90].replace('\n',' '))

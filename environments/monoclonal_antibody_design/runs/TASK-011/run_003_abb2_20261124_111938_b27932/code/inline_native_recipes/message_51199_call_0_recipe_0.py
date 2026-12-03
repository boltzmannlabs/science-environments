import json
d=json.load(open('/home/boltzmann10/.sci/processes.json'))
for p in d[-8:]:
    print(p.get('pid'), '|', p.get('sci_home'), '|', p.get('purpose'), '|', p.get('argv','')[:80] if p.get('argv') else '')

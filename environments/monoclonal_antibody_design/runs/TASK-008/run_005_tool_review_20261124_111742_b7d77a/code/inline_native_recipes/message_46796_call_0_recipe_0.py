import json
d=json.load(open('/home/boltzmann10/.sci/spawn-ledger.json'))
for e in d:
    if 'b7d77a' in json.dumps(e):
        print(json.dumps(e, indent=1))

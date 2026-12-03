import json
d=json.load(open('/home/boltzmann10/.sci/spawn-ledger.json'))
# print last 3 entries
for e in d[-3:]:
    print(json.dumps(e, indent=1))

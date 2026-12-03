import json
p=json.load(open('results/raw/boltz2_payloads.json'))
native=[x for x in p if x['member_id']=='native_reference'][0]
print(json.dumps(native['experiment_data']))

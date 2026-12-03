import json
p=json.load(open('results/raw/boltz2_payloads.json'))
for m in p:
    if m['member_id'] in ('igdesign_hcdr3_top1','native_reference'): continue
    print("=== "+m['member_id'])
    print(m['VH'])
    print(m['VL'])

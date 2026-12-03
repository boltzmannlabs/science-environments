import json
p=json.load(open('results/raw/boltz2_payloads.json'))
# print member vh cdr3 for first igdesign hcdr3 top1 to double check what I submitted
m=[x for x in p if x['member_id']=='igdesign_hcdr3_top1'][0]
print(m['VH'][96:112])

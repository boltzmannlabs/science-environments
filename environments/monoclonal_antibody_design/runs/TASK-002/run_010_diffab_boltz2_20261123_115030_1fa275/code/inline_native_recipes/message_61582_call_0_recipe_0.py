import json
p='execution/execution_closure_v2/result_review_ledger_record.json'
d=json.load(open(p))
print('current plan_sha256 repr:',repr(d['plan_sha256']))
d['plan_sha256']=json.loads(d['plan_sha256']) if d['plan_sha256'].startswith('"') else d['plan_sha256']
json.dump(d,open(p,'w'),indent=2)
print('fixed plan_sha256:',d['plan_sha256'])

import json
p='reviews/run_004/result_review_ledger_record.json'
d=json.load(open(p))
d['artifacts'][0]['path']='reviews/run_004/result_review_task2_run004.json'
json.dump(d,open(p,'w'),indent=2)

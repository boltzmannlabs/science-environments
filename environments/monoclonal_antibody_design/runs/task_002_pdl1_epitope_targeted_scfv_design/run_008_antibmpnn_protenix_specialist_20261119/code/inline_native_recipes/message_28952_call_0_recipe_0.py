import json
r=json.load(open('w2_platform/submission_receipt.json'))
r['status_blocker']={
 'checked_utc':'2026-11-19T19:34:5xZ',
 'boltzmann_status_response':{'message':'No Output Found','error':'No Output Found','stage':'status','status':'unknown','safe_to_retry':False},
 'contract_action':'Result-service blocker: polling attempt ended per plugin contract; no repeat status/diagnostics; no resubmission; job outcome UNKNOWN (not failed). Recheck same doc_id only on explicit request or service fix.'
}
json.dump(r,open('w2_platform/submission_receipt.json','w'),indent=2)
print('blocker recorded')

import json
p='w2_platform/submission_receipt.json'
r=json.load(open(p))
r['status_blocker']['rechecks'] = r['status_blocker'].get('rechecks', []) + [
  {'checked_utc':'2026-11-19T20:10Z','response':{'message':'No Output Found','status':'unknown','safe_to_retry':False},
   'trigger':'hourly monitor 484d4ebdc2ce reconcile instruction'}]
json.dump(r,open(p,'w'),indent=2)
print('recheck #2 recorded:', len(r['status_blocker']['rechecks']), 'total')

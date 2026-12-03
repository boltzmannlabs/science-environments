import json, urllib.request
q={"query":{"type":"terminal","service":"full_text","parameters":{"value":"PD-L1 antibody"}},"return_type":"entry","request_options":{"paginate":{"start":0,"rows":100}}}
req=urllib.request.Request('https://search.rcsb.org/rcsbsearch/v2/query',data=json.dumps(q).encode(),headers={'Content-Type':'application/json','User-Agent':'SciAgent'})
try:
 d=json.load(urllib.request.urlopen(req,timeout=60)); print([x.get('identifier') for x in d.get('result_set',[])][:100])
except Exception as e: print(type(e).__name__,e)

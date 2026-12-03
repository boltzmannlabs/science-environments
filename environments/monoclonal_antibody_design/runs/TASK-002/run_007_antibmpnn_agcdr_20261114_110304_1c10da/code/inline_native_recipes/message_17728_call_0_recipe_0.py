import json, urllib.request, urllib.error, re
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env').read()).group(0)
req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
    data=json.dumps({'docId':'6af8443c9850a93adf67ca50','job_name':'epitope_abgen'}).encode(),
    headers={'Authorization':"[REDACTED]"+key,'Content-Type':'application/json'}, method='GET')
try:
    r = json.load(urllib.request.urlopen(req, timeout=45))
    print('DESIGN OUTPUT READY:', r.get('status'))
    json.dump(r, open('/home/boltzmann10/.sci/cache/scratch/task002/raw_design.json','w'), indent=1)
    od = r.get('OutputData') or {}
    print('OutputData keys:', list(od.keys()) if isinstance(od, dict) else str(od)[:200])
except urllib.error.HTTPError as e:
    print('design job still pending:', e.code)

import json, urllib.request, urllib.error, re, glob
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env').read()).group(0)
doc = '6af8443c9850a93adf67ca50'
req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
    data=json.dumps({'docId': doc, 'job_name': 'epitope_abgen'}).encode(),
    headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
try:
    r = json.load(urllib.request.urlopen(req, timeout=45))
    print('OUTPUT FOUND:', json.dumps(r)[:300])
except urllib.error.HTTPError as e:
    print('final check:', e.code, e.read()[:120])
# receipts
for f in glob.glob('/home/boltzmann10/.sci/plugin-data/agent-plugin-boltzmann-*/upload-receipts-v1/*.json'):
    d = json.load(open(f))
    if doc in json.dumps(d):
        for entry in (d if isinstance(d, list) else d.get('receipts', [d])):
            if doc in json.dumps(entry):
                print('receipt:', json.dumps(entry)[:400])

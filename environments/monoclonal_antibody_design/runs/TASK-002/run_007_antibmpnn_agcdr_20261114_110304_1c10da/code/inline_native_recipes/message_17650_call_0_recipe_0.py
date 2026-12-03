import json, urllib.request, urllib.error, re
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env').read()).group(0)
def call(path, payload, method='GET'):
    req = urllib.request.Request('https://nodeapis.boltzmann.co'+path,
        data=json.dumps(payload).encode(),
        headers={'Authorization':"[REDACTED]"+key,'Content-Type':'application/json'}, method=method)
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        return f'HTTP {e.code}: {e.read()[:100]}'
print('GET fetchdocdetails:', str(call('/fetchdocdetails', {'docId':'6af8443c9850a93adf67ca50','job_name':'epitope_abgen'}))[:400])
print('GET v5 fetcher:', str(call('/v5/tools/mongodb_fetcher', {'docId':'6af8443c9850a93adf67ca50','job_name':'epitope_abgen'}))[:400])

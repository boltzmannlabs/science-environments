import json, urllib.request, urllib.error, re
keys = {p: re.search(r'[A-Za-z0-9_-]{64}', open(f'/home/boltzmann10/.sci/profiles/{p}/.env').read()).group(0)
        for p in ['antibody_design_monoclonal','monoclonal_antibody_design_tools','antibody20261113']}
def call(path, payload, key, method='GET'):
    req = urllib.request.Request('https://nodeapis.boltzmann.co'+path,
        data=json.dumps(payload).encode(),
        headers={'Authorization':"[REDACTED]"+key,'Content-Type':'application/json'}, method=method)
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        return f'HTTP {e.code}: {e.read()[:80]}'
for p, k in keys.items():
    r = call('/fetchdocdetails', {'docId':'6af8443c9850a93adf67ca50','job_name':'epitope_abgen'}, k)
    s = json.dumps(r, default=str)[:300] if not isinstance(r, str) else r
    print(p, '->', s)
    if not isinstance(r, str) and not r.get('status') is False:
        break

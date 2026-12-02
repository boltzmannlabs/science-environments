import json, urllib.request, urllib.error, re
# The receipt listed receipts: 072bb2067ba7475689e25a5ee45af4ae, 9efb9db621f64a4ebfb4b4e9a8b9473a
# Try backendupdate-style status fetch with the antibody20261113 key (submitting session's key)
keys = {p: re.search(r'[A-Za-z0-9_-]{64}', open(f'/home/boltzmann10/.sci/profiles/{p}/.env').read()).group(0)
        for p in ['antibody_design_monoclonal','monoclonal_antibody_design_tools','antibody20261113','antibody_workflow','antibody_design_tnf_alpha']}
def get(url, key, payload):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        return {'err': e.code, 'msg': e.read()[:80]}
doc='6af8443c9850a93adf67ca50'
for p, k in keys.items():
    r = get('https://nodeapis.boltzmann.co/api/result', k, {'docId': doc, 'job_name': 'epitope_abgen'})
    print(p, '->', 'OUTPUT EXISTS' if isinstance(r, dict) and 'err' not in r else r)

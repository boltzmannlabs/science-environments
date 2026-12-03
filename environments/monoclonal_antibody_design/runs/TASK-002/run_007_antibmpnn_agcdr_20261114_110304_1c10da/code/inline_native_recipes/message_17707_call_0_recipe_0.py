import json, urllib.request, urllib.error, re, os
def key_of(p):
    f = f'/home/boltzmann10/.sci/profiles/{p}/.env'
    if not os.path.exists(f): return None
    m = re.search(r'[A-Za-z0-9_-]{64}', open(f).read())
    return m.group(0) if m else None
profiles = ['antibody_design_monoclonal','monoclonal_antibody_design_tools','antibody20261113','antibody_workflow','antibody_design_tnf_alpha','ahdc','antibody_workflow_tnf_alpha']
def get(url, key, payload):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
doc='6af8443c9850a93adf67ca50'
for p in profiles:
    k = key_of(p)
    if not k: 
        print(p, '-> no 64-char key'); continue
    r = get('https://nodeapis.boltzmann.co/api/result', k, {'docId': doc, 'job_name': 'epitope_abgen'})
    print(p, '->', 'OUTPUT EXISTS' if isinstance(r, dict) and 'err' not in r else f"err {r.get('err')}")

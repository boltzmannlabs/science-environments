# try all profile keys for one eval job — find which can read Boltz2 evals submitted via plugin
import json, urllib.request, urllib.error, re, os
def key_of(p):
    f = f'/home/boltzmann10/.sci/profiles/{p}/.env'
    if not os.path.exists(f): return None
    m = re.search(r'[A-Za-z0-9_-]{64}', open(f).read())
    return m.group(0) if m else None
def get(doc, key):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': 'Boltz2'}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
doc = '6af886d39030bff41644818c'
for p in ['antibody_design_monoclonal','monoclonal_antibody_design_tools','antibody20261113','ahdc','antibody_workflow','antibody_workflow_tnf_alpha','default']:
    k = key_of(p)
    if not k: continue
    r = get(doc, k)
    print(p, '->', 'READY ' + str(r.get('status')) if 'err' not in r else f"err {r['err']}")

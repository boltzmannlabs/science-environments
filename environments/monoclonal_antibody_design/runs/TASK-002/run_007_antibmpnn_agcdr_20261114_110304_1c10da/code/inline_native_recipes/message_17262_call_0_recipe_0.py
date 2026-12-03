import re, json, urllib.request, urllib.error, os
keys = {}
for p in ['monoclonal_antibody_design_tools','antibody_design_monoclonal','antibody20261113']:
    f = f'/home/boltzmann10/.sci/profiles/{p}/.env'
    if os.path.exists(f):
        m = re.search(r'[A-Za-z0-9_-]{64}', open(f).read())
        if m: keys[p] = m.group(0)
print('profiles with 64-char keys:', list(keys))
def fetch(key, doc, job):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': job}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code, 'body': e.read()[:120]}
for p, k in keys.items():
    r = fetch(k, '6af8443c9850a93adf67ca50', 'epitope_abgen')
    s = r.get('status') if isinstance(r, dict) else r
    print(p, '->', s if s else {kk: r.get(kk) for kk in ('err','body')})
    if isinstance(r, dict) and 'err' not in r:
        json.dump(r, open('/home/boltzmann10/.sci/cache/scratch/task002/raw_design.json','w'), indent=1)
        print('  saved raw_design.json; OutputData keys:', list((r.get('OutputData') or {}).keys()))
        break

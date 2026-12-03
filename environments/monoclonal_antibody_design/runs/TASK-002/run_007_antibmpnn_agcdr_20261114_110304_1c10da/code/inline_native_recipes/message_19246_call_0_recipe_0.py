import json, urllib.request, urllib.error, re
doc = '6af887559030bff416448286'
for prof in ['monoclonal_antibody_design_tools', 'antibody_design_monoclonal', 'antibody20261113']:
    try:
        key = re.search(r'[A-Za-z0-9_-]{64}', open(f'/home/boltzmann10/.sci/profiles/{prof}/.env').read()).group(0)
    except Exception:
        print(prof, 'no key'); continue
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': 'epitope_abgen'}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        r = json.load(urllib.request.urlopen(req, timeout=45))
        print(prof, 'OUTPUT:', json.dumps(r)[:500])
        json.dump(r, open('/home/boltzmann10/.sci/cache/scratch/task002/task003_run003_epitope_abgen_result.json','w'), indent=1)
    except urllib.error.HTTPError as e:
        print(prof, e.code)

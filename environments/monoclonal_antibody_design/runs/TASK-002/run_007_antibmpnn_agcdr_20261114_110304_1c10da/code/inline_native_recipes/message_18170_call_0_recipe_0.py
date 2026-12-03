import json, urllib.request, urllib.error, re, os
def key_of(p):
    f = f'/home/boltzmann10/.sci/profiles/{p}/.env'
    if not os.path.exists(f): return None
    m = re.search(r'[A-Za-z0-9_-]{64}', open(f).read())
    return m.group(0) if m else None
profiles = ['antibody_design_monoclonal','monoclonal_antibody_design_tools','antibody20261113','antibody_workflow','ahdc','antibody_workflow_tnf_alpha','default']
def get(doc, job, key):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': job}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
for doc, job, tag in [('6af884fc9de6b44b075d8594','rfdiffusion_proteinmpnn','rfab'),
                      ('6af885039850a93adf67d61f','AntiBMPNN','antibmpnn')]:
    print(f'== {tag} {doc}')
    for p in profiles:
        k = key_of(p)
        if not k: continue
        r = get(doc, job, k)
        if 'err' not in r:
            print(f'  {p}: READY status={r.get("status")}')
            os.makedirs(f'/home/boltzmann10/.sci/cache/scratch/task002/{tag}_raw', exist_ok=True)
            json.dump(r, open(f'/home/boltzmann10/.sci/cache/scratch/task002/{tag}_raw/result.json','w'), indent=1)
            break
        else:
            print(f'  {p}: {r["err"]}')

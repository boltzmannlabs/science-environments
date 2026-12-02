import json, urllib.request, urllib.error, re, time, os
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env').read()).group(0)
def get(doc, job):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': job}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
jobs = [('6af884fc9de6b44b075d8594','rfdiffusion_proteinmpnn','rfab'),
        ('6af885039850a93adf67d61f','AntiBMPNN','antibmpnn'),
        ('6af8443c9850a93adf67ca50','epitope_abgen','design')]
for _ in range(10):
    done = 0
    for doc, job, tag in jobs:
        r = get(doc, job)
        if 'err' not in r:
            os.makedirs(f'/home/boltzmann10/.sci/cache/scratch/task002/{tag}_raw', exist_ok=True)
            json.dump(r, open(f'/home/boltzmann10/.sci/cache/scratch/task002/{tag}_raw/result.json','w'), indent=1)
            print(f'{tag}: READY status={r.get("status")}', flush=True)
            done += 1
        else:
            print(f'{tag}: pending {r["err"]}', flush=True)
    if done == len(jobs): break
    time.sleep(30)

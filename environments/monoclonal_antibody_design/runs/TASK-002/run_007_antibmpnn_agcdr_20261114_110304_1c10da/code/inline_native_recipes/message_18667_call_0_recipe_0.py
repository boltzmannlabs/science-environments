import json, urllib.request, urllib.error, re, time, os
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env').read()).group(0)
jobs = [('6af88f88d29658acc304edab','agcdr1_cand0'), ('6af88f8f445ae94313c3c96e','agcdr1_cand1'),
        ('6af88f96239a6b9f38bec682','agcdr1_cand2'), ('6af88f9d445ae94313c3c983','agcdr1_cand3'),
        ('6af88fa49850a93adf67da68','agcdr1_cand4'), ('6af88faf9850a93adf67da73','agcdr1_cand5'),
        ('6af88fb6239a6b9f38bec694','agcdr1_cand6'), ('6af88fbd445ae94313c3c9c0','agcdr1_cand7')]
def get(doc):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': 'Boltz2'}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
pending = {d: t for d, t in jobs}
for _ in range(50):
    for doc, tag in list(pending.items()):
        r = get(doc)
        if 'err' not in r:
            od = r.get('OutputData') or {}
            os.makedirs(f'/home/boltzmann10/.sci/cache/scratch/task002/eval_{tag}_raw', exist_ok=True)
            json.dump(r, open(f'/home/boltzmann10/.sci/cache/scratch/task002/eval_{tag}_raw/result.json','w'), indent=1)
            zp = od.get('zip_path') if isinstance(od, dict) else None
            link = zp.get('download_link') if isinstance(zp, dict) else None
            if isinstance(link, list): link = link[0] if link else None
            if link:
                try:
                    with urllib.request.urlopen(urllib.request.Request(link), timeout=300) as resp:
                        data = resp.read()
                    open(f'/home/boltzmann10/.sci/cache/scratch/task002/eval_{tag}_raw/zip_path.zip','wb').write(data)
                    os.system(f'cd /home/boltzmann10/.sci/cache/scratch/task002 && unzip -o -q eval_{tag}_raw/zip_path.zip -d eval_{tag}_raw/full')
                    print(f'{tag}: READY', flush=True)
                except Exception as e:
                    print(f'{tag}: download fail {e}', flush=True)
            del pending[doc]
    if not pending: break
    time.sleep(30)
print('remaining:', list(pending.values()))

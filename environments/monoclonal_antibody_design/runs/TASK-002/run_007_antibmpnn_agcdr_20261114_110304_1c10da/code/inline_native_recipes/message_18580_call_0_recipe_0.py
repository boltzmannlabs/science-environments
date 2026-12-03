import json, urllib.request, urllib.error, re, time, os
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env').read()).group(0)
jobs = [('6af88aed9850a93adf67d954','cand0_v2'), ('6af88b14d29658acc304ecc0','cand1_v2'),
        ('6af88af6239a6b9f38bec57b','cand2_v2'), ('6af88afc9de6b44b075d88fd','cand3_v2'),
        ('6af88b05445ae94313c3c6cc','recomb_23_v2')]
def get(doc):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': 'Boltz2'}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
pending = {d: t for d, t in jobs}
for _ in range(40):
    for doc, tag in list(pending.items()):
        r = get(doc)
        if 'err' not in r:
            od = r.get('OutputData') or {}
            os.makedirs(f'/home/boltzmann10/.sci/cache/scratch/task002/eval_{tag}_raw', exist_ok=True)
            json.dump(r, open(f'/home/boltzmann10/.sci/cache/scratch/task002/eval_{tag}_raw/result.json','w'), indent=1)
            got = []
            for k, v in od.items():
                if isinstance(v, dict):
                    link = v.get('download_link')
                    link = link[0] if isinstance(link, list) else link
                    if isinstance(link, str) and link.startswith('http'):
                        try:
                            with urllib.request.urlopen(urllib.request.Request(link), timeout=300) as resp:
                                data = resp.read()
                            ext = '.zip' if data[:2] == b'PK' else '.bin'
                            open(f'/home/boltzmann10/.sci/cache/scratch/task002/eval_{tag}_raw/{k}{ext}','wb').write(data)
                            got.append((k, len(data)))
                        except Exception:
                            got.append((k, 'FAIL'))
            print(f'{tag}: READY {got}', flush=True)
            del pending[doc]
    if not pending: break
    time.sleep(30)
print('remaining:', list(pending.values()))

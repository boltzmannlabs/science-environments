import json, urllib.request, urllib.error, re, time, os
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env').read()).group(0)
def get(doc):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': 'agcdr_diff'}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
doc='6af88d4b9de6b44b075d8990'
for i in range(60):
    r = get(doc)
    if 'err' not in r:
        print('AGCDR_DIFF READY')
        os.makedirs('/home/boltzmann10/.sci/cache/scratch/task002/agcdr_raw', exist_ok=True)
        json.dump(r, open('/home/boltzmann10/.sci/cache/scratch/task002/agcdr_raw/result.json','w'), indent=1)
        od = r.get('OutputData') or {}
        print('keys:', list(od.keys()) if isinstance(od, dict) else str(od)[:200])
        for k, v in (od.items() if isinstance(od, dict) else []):
            if isinstance(v, dict):
                link = v.get('download_link')
                link = link[0] if isinstance(link, list) else link
                if isinstance(link, str) and link.startswith('http'):
                    try:
                        with urllib.request.urlopen(urllib.request.Request(link), timeout=300) as resp:
                            data = resp.read()
                        ext = '.zip' if data[:2] == b'PK' else '.bin'
                        open(f'/home/boltzmann10/.sci/cache/scratch/task002/agcdr_raw/{k}{ext}','wb').write(data)
                        print(f'  {k}: {len(data)} bytes')
                    except Exception as e:
                        print(f'  {k}: FAIL {e}')
        break
    if i % 4 == 0: print(f'{i*30}s: pending {r.get("err")}', flush=True)
    time.sleep(30)
else:
    print('TIMEOUT 30min')

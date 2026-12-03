import json, urllib.request, urllib.error, re, time, os
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env').read()).group(0)
def get(doc, job):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': job}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
doc='6af88dea445ae94313c3c8c6'
for i in range(40):
    r = get(doc, 'AntiBMPNN')
    if 'err' not in r:
        print('READY')
        os.makedirs('/home/boltzmann10/.sci/cache/scratch/task002/agcdr1_bmpnn_raw', exist_ok=True)
        json.dump(r, open('/home/boltzmann10/.sci/cache/scratch/task002/agcdr1_bmpnn_raw/result.json','w'), indent=1)
        od = r.get('OutputData') or {}
        for k, v in (od.items() if isinstance(od, dict) else []):
            if isinstance(v, dict):
                link = v.get('download_link')
                link = link[0] if isinstance(link, list) else link
                if isinstance(link, str) and link.startswith('http'):
                    with urllib.request.urlopen(urllib.request.Request(link), timeout=300) as resp:
                        data = resp.read()
                    ext = '.zip' if data[:2] == b'PK' else '.bin'
                    open(f'/home/boltzmann10/.sci/cache/scratch/task002/agcdr1_bmpnn_raw/{k}{ext}','wb').write(data)
                    print(f'  {k}: {len(data)} bytes')
        break
    time.sleep(20)
else:
    print('TIMEOUT')
# also check design job
r2 = get('6af8443c9850a93adf67ca50', 'epitope_abgen')
print('epitope_abgen:', 'READY' if 'err' not in r2 else 'pending')

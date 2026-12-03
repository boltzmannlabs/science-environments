import re, json, time, urllib.request, urllib.error
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env').read()).group(0)
def fetch(doc, job):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': job}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code, 'body': e.read()[:120]}
for i in range(40):  # up to ~20 min
    r = fetch('6af8443c9850a93adf67ca50', 'epitope_abgen')
    if isinstance(r, dict) and 'err' not in r:
        print('OUTPUT READY at attempt', i+1)
        json.dump(r, open('/home/boltzmann10/.sci/cache/scratch/task002/raw_design.json','w'), indent=1)
        od = r.get('OutputData') or {}
        print('OutputData keys:', list(od.keys()) if isinstance(od, dict) else str(od)[:200])
        # auto-download zip if present
        zp = od.get('zip_path') or od.get('outputs') if isinstance(od, dict) else None
        link = None
        if isinstance(zp, dict):
            link = zp.get('download_link')
            if isinstance(link, list): link = link[0] if link else None
        if link:
            import os
            os.makedirs('/home/boltzmann10/.sci/cache/scratch/task002/epitope_abgen_raw', exist_ok=True)
            with urllib.request.urlopen(urllib.request.Request(link), timeout=300) as resp, open('/home/boltzmann10/.sci/cache/scratch/task002/epitope_abgen_raw/outputs.zip','wb') as out:
                out.write(resp.read())
            print('downloaded outputs.zip', os.path.getsize('/home/boltzmann10/.sci/cache/scratch/task002/epitope_abgen_raw/outputs.zip'), 'bytes')
        break
    print(f'attempt {i+1}: {r}', flush=True)
    time.sleep(30)

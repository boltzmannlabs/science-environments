import json, urllib.request, urllib.error, re, time, os
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env').read()).group(0)
jobs = [('6af92bd89850a93adf67dfca','AntiBMPNN','task009_antibmpnn'),
        ('6af92bea9030bff416448a17','Boltz2','task009_refcontrol')]
def get(doc, jn):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': jn}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
pending = {(d,j): t for d,j,t in jobs}
base='/home/boltzmann10/.sci/cache/scratch/task002'
for cycle in range(40):
    for (d,j), t in list(pending.items()):
        r = get(d, j)
        if 'err' not in r:
            od = r.get('OutputData') or {}
            os.makedirs(f'{base}/task009_{t}', exist_ok=True)
            json.dump(r, open(f'{base}/task009_{t}/result.json','w'), indent=1)
            link = None
            if j == 'Boltz2':
                zp = od.get('zip_path') or od.get('pdb_zip') or {}
                link = zp.get('download_link') if isinstance(zp, dict) else None
            else:
                di = od.get('datainfo') or {}
                link = di.get('output_path')
            if isinstance(link, list): link = link[0] if link else None
            if link:
                try:
                    with urllib.request.urlopen(urllib.request.Request(link), timeout=300) as resp:
                        data = resp.read()
                    open(f'{base}/task009_{t}/out.bin','wb').write(data)
                    print(f'{t}: READY ({len(data)} bytes)', flush=True)
                except Exception as e:
                    print(f'{t}: result but download fail {e}', flush=True)
            else:
                print(f'{t}: result, no link; keys={list(od)[:6]}', flush=True)
            del pending[(d,j)]
    if not pending: break
    time.sleep(30)
print('remaining:', [t for t in pending.values()] or 'none')

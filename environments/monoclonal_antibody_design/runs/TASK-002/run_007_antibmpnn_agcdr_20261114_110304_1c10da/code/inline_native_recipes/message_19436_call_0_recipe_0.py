import json, urllib.request, urllib.error, re, time
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env').read()).group(0)
# check status via submit endpoint read + receipts
import glob
for f in glob.glob('/home/boltzmann10/.sci/plugin-data/agent-plugin-boltzmann-*/upload-receipts-v1/*.json'):
    txt = open(f).read()
    if '6af92bd89850a93adf67dfca' in txt:
        d = json.loads(txt)
        items = d if isinstance(d, list) else [d]
        for e in items:
            if '6af92bd8' in json.dumps(e):
                print('receipt:', json.dumps(e)[:300])
# keep polling up to ~20 more min, then decide
ok = False
for i in range(60):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': '6af92bd89850a93adf67dfca', 'job_name': 'AntiBMPNN'}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        r = json.load(urllib.request.urlopen(req, timeout=45))
        json.dump(r, open('/home/boltzmann10/.sci/cache/scratch/task002/task009_antibmpnn_result.json','w'), indent=1)
        link = ((r.get('OutputData') or {}).get('datainfo') or {}).get('output_path')
        if link:
            with urllib.request.urlopen(urllib.request.Request(link), timeout=120) as resp:
                d = resp.read()
            open('/home/boltzmann10/.sci/cache/scratch/task002/task009_antibmpnn_out.zip','wb').write(d)
            print('READY, downloaded', len(d))
        ok = True
        break
    except urllib.error.HTTPError:
        time.sleep(20)
print('done' if ok else 'PENDING ~1h total')

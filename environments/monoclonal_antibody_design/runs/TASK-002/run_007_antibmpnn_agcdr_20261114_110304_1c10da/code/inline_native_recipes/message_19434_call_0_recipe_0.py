import json, urllib.request, urllib.error, re, time
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env').read()).group(0)
ok = False
for i in range(85):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': '6af92bd89850a93adf67dfca', 'job_name': 'AntiBMPNN'}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        r = json.load(urllib.request.urlopen(req, timeout=45))
        od = r.get('OutputData') or {}
        link = (od.get('datainfo') or {}).get('output_path')
        json.dump(r, open('task009_antibmpnn_result.json','w'), indent=1)
        if link:
            with urllib.request.urlopen(urllib.request.Request(link), timeout=120) as resp:
                d = resp.read()
            open('task009_antibmpnn_out.zip','wb').write(d)
            print('READY, downloaded', len(d))
        else:
            print('result, keys:', list(od)[:8])
        ok = True
        break
    except urllib.error.HTTPError as e:
        if i % 15 == 0: print('poll', i, e.code, flush=True)
        time.sleep(20)
print('done' if ok else 'STILL PENDING after ~28 more min')

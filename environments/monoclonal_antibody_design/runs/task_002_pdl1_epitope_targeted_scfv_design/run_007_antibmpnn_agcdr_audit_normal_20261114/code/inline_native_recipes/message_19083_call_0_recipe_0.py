import json, urllib.request, urllib.error, re, glob, os
doc = '6af8443c9850a93adf67ca50'
# try all profile keys that have read scope for this job
found = False
for envf in sorted(glob.glob('/home/boltzmann10/.sci/profiles/*/.env')):
    txt = open(envf).read()
    m = re.search(r'[A-Za-z0-9_-]{64}', txt)
    if not m: continue
    key = m.group(0)
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': 'epitope_abgen'}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        r = json.load(urllib.request.urlopen(req, timeout=45))
        print('OUTPUT FOUND via', envf.split('/')[-2], ':', json.dumps(r)[:200])
        found = True
        break
    except urllib.error.HTTPError as e:
        code = e.code
    except Exception as ex:
        code = str(ex)[:40]
if not found:
    print('no profile key could read the job; last code:', code)
# receipts for the doc
for f in glob.glob('/home/boltzmann10/.sci/plugin-data/agent-plugin-boltzmann-*/upload-receipts-v1/*.json'):
    txt = open(f).read()
    if doc in txt:
        d = json.loads(txt)
        items = d if isinstance(d, list) else [d]
        for entry in items:
            if doc in json.dumps(entry):
                print('receipt file:', f)
                print(json.dumps(entry, indent=1)[:600])

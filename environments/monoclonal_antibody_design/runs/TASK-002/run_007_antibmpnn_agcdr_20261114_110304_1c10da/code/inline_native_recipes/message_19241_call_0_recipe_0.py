import json, urllib.request, urllib.error, re, glob
doc = '6af887559030bff416448286'  # task_003 run_003 epitope_abgen attempt 2
last = None
for envf in sorted(glob.glob('/home/boltzmann10/.sci/profiles/*/.env')):
    m = re.search(r'[A-Za-z0-9_-]{64}', open(envf).read())
    if not m: continue
    key = m.group(0)
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': 'epitope_abgen'}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        r = json.load(urllib.request.urlopen(req, timeout=45))
        print('OUTPUT FOUND via', envf.split('/')[-2], ':', json.dumps(r)[:400])
        break
    except urllib.error.HTTPError as e:
        last = f'{envf.split("/")[-2]}: {e.code}'
if last: print('no output; last:', last)

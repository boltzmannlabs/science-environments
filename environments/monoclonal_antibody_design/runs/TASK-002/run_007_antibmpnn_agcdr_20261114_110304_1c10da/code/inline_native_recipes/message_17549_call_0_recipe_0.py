import json, urllib.request, urllib.error, re
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env').read()).group(0)
def get(path, payload):
    req = urllib.request.Request('https://nodeapis.boltzmann.co'+path,
        data=json.dumps(payload).encode(),
        headers={'Authorization':"[REDACTED]"+key,'Content-Type':'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        return f'HTTP {e.code}: {e.read()[:80]}'
    except Exception as e:
        return str(e)[:80]
for path in ['/api/status','/api/job','/api/job-status','/api/experiment','/api/history']:
    print(path, '->', str(get(path, {'docId':'6af8443c9850a93adf67ca50','job_name':'epitope_abgen'}))[:120])

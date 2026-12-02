import json, urllib.request

key = None
for line in open('/home/boltzmann10/.sci/.env'):
    if line.startswith('BOLTZMANN_API_KEY='):
        key = line.strip().split('=',1)[1].strip().strip('"').strip("'")

BASE = 'https://nodeapis.boltzmann.co'

def call(path, body=None, method='GET'):
    req = urllib.request.Request(f"{BASE}{path}", data=json.dumps(body).encode() if body is not None else None, method=method)
    req.add_header('Content-Type', 'application/json')
    req.add_header('Authorization', f'Bearer {key}')
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode()[:600]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:200]
    except Exception as e:
        return None, str(e)[:200]

# 1. get-projects with bearer (connector's auth gate)
s, b = call('/api/get-projects')
print('get-projects:', s, b[:300])
print()
# 2. plausible listing endpoints
for p in ('/api/get-jobs','/api/get-experiments','/api/list-jobs','/api/get-results','/api/jobs/list'):
    s, b = call(p)
    print(p, '->', s, (b[:120] if b else ''))

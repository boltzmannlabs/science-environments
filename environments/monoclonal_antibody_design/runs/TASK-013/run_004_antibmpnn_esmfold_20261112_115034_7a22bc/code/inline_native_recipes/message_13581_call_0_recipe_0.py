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
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:150]
    except Exception as e:
        return None, str(e)[:150]

candidates = [
    '/api/get-user-jobs', '/api/get-all-results', '/api/get-submissions',
    '/api/get-documents', '/api/get-collection', '/api/collections',
    '/api/history', '/api/get-recent-jobs', '/api/user/jobs',
]
for p in candidates:
    s, b = call(p)
    if s == 200:
        print(p, '-> 200', b[:400])
    else:
        snippet = '404' if s == 404 else f'{s} {b[:80] if b else ""}'
        print(p, '->', snippet)

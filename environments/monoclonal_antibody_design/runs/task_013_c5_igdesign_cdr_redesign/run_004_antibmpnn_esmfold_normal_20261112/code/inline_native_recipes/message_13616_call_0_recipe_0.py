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
        return e.code, e.read().decode()[:200]
    except Exception as e:
        return None, str(e)[:150]

COLL = 'boltz_structure_prediction'
# common mongo-listing style endpoints
tries = [
    ('/api/get-documents', {'collection': COLL}),
    ('/api/get-data', {'collection': COLL}),
    ('/api/get-collection-data', {'collection': COLL}),
    ('/api/get-all', {'collection': COLL}),
    ('/api/get-result-by-collection', {'collection': COLL}),
    ('/api/list', {'collection': COLL}),
]
for p, b in tries:
    s, r = call(p, b)
    ok = s == 200
    print(p, '->', s, (r[:200] if r and (ok or s!=404) else '404'))
    if ok:
        break

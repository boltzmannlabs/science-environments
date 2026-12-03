import os, json, urllib.request

# load key from profile .env
key = None
for line in open('/home/boltzmann10/.sci/.env'):
    if line.startswith('BOLTZMANN_API_KEY='):
        key = line.strip().split('=',1)[1].strip().strip('"').strip("'")
print("key loaded:", bool(key), "len:", len(key or ''))

BASE = 'https://nodeapis.boltzmann.co'
def call(path, body=None, method='GET'):
    url = f"{BASE}{path}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header('Content-Type', 'application/json')
    req.add_header('x-api-key', key)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:800]
    except Exception as e:
        return None, str(e)[:400]

s, b = call('/api/get-projects')
print("get-projects:", s, (b[:300] if isinstance(b,str) else b))
if s == 200:
    json.dump({'key_source': '/home/boltzmann10/.sci/.env'}, open('/tmp/keysrc.json','w'))

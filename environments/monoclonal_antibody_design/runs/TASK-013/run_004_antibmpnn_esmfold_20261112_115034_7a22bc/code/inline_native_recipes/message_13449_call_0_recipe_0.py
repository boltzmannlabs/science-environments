import os, json, urllib.request

key = os.environ.get('BOLTZMANN_API_KEY') or ''
print("key present:", bool(key), "len:", len(key))
BASE = 'https://nodeapis.boltzmann.co'

def call(path, body=None, method='GET'):
    url = f"{BASE}{path}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header('Content-Type', 'application/json')
    req.add_header('x-api-key', key)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode()[:3000]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:1000]
    except Exception as e:
        return None, str(e)[:500]

# auth check + project listing
s, b = call('/api/get-projects')
print("get-projects:", s, b[:500])

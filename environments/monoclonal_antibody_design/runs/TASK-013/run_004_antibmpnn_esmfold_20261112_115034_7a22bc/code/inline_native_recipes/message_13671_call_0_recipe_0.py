import json, urllib.request

key = None
for line in open('/home/boltzmann10/.sci/.env'):
    if line.startswith('BOLTZMANN_API_KEY='):
        key = line.strip().split('=',1)[1].strip().strip('"').strip("'")

BASE = 'https://nodeapis.boltzmann.co'
def call(path, method='GET'):
    req = urllib.request.Request(f"{BASE}{path}", method=method)
    req.add_header('Authorization', f'Bearer {key}')
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, r.read().decode()[:3000]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:150]
    except Exception as e:
        return None, str(e)[:100]

for p in ('/api/openapi.json','/openapi.json','/api/swagger.json','/api/docs','/api/health'):
    s, b = call(p)
    print(p, '->', s, (b[:200] if b else ''))
    if s == 200 and 'openapi' in (b or '').lower()[:200]:
        print("FULL SPEC FOUND")
        break

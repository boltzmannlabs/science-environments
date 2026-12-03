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

s, b = call('/api/get-projects')
d = json.loads(b)
for p in d['projects']:
    print(p['_id'], '|', p['name'], '|', p.get('collectionsUsed'))
print()
# try project detail with experiments
pid = None
for p in d['projects']:
    if any('boltz' in c.lower() for c in p.get('collectionsUsed', [])):
        pid = p['_id']; pname = p['name']; break
print("candidate project:", pid, pname)
if pid:
    for path, body in [
        ('/api/get-project', {'projectId': pid}),
        ('/api/get-project-details', {'projectId': pid}),
        ('/api/get-experiments-by-project', {'projectId': pid}),
        ('/api/project', {'projectId': pid, 'project_id': pid}),
    ]:
        s, b = call(path, body)
        print(path, '->', s, b[:200] if b else '')

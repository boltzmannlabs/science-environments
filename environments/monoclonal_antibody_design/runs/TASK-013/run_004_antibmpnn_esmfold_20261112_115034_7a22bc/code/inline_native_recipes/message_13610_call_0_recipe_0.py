import json, urllib.request

key = None
for line in open('/home/boltzmann10/.sci/.env'):
    if line.startswith('BOLTZMANN_API_KEY='):
        key = line.strip().split('=',1)[1].strip().strip('"').strip("'")

BASE = 'https://nodeapis.boltzmann.co'

def call(path, body, method='GET'):
    req = urllib.request.Request(f"{BASE}{path}", data=json.dumps(body).encode(), method=method)
    req.add_header('Content-Type', 'application/json')
    req.add_header('Authorization', f'Bearer {key}')
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read().decode()[:400]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:250]
    except Exception as e:
        return None, str(e)[:200]

# try job_name-only lookups
print(call('/api/result', {'job_name': 'Boltz2'}))
print(call('/api/result', {'jobName': 'Boltz2'}))
print(call('/api/result', {'collection': 'boltz_structure_prediction', 'job_name': 'Boltz2'}))
# maybe there's a search endpoint
for p in ('/api/search','/api/find','/api/query'):
    s,b = call(p, {'job_name':'Boltz2','query':{}})
    print(p, s, (b or '')[:150])

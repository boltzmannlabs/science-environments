import json, urllib.request, urllib.parse

key = None
for line in open('/home/boltzmann10/.sci/.env'):
    if line.startswith('BOLTZMANN_API_KEY='):
        key = line.strip().split('=',1)[1].strip().strip('"').strip("'")

BASE = 'https://nodeapis.boltzmann.co'

# memory says: GET /api/result with JSON body {docId, job_name}; also try apiToken in query string AND header variants
def try_result(doc_id, job_name):
    body = {'docId': doc_id, 'job_name': job_name, 'apiToken': key}
    results = {}
    # variant 1: header x-api-key + GET with body
    for hdr_name in ('x-api-key', 'apiToken', 'Authorization'):
        try:
            req = urllib.request.Request(f"{BASE}/api/result", data=json.dumps({'docId': doc_id, 'job_name': job_name}).encode(), method='GET')
            req.add_header('Content-Type', 'application/json')
            req.add_header(hdr_name, key)
            with urllib.request.urlopen(req, timeout=30) as r:
                return f"hdr:{hdr_name}", r.status, r.read().decode()[:400]
        except urllib.error.HTTPError as e:
            results[f"hdr:{hdr_name}"] = (e.code, e.read().decode()[:200])
        except Exception as e:
            results[f"hdr:{hdr_name}"] = str(e)[:200]
    return None, results

# We don't know doc_id for the timed-out Boltz2 job. Try listing experiments for Boltz2
def call(path, body=None, method='GET'):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{BASE}{path}", data=data, method=method)
    req.add_header('Content-Type', 'application/json')
    req.add_header('x-api-key', key)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:500]
    except Exception as e:
        return None, str(e)[:300]

for p, b in [
    ('/api/get-experiments', {'job_name': 'Boltz2'}),
    ('/api/jobs', {}),
    ('/api/experiments', {'job_name': 'Boltz2'}),
]:
    s, r = call(p, b)
    print(p, '->', s, (r[:300] if isinstance(r, str) else r))

import json, urllib.request, urllib.parse

key = None
for line in open('/home/boltzmann10/.sci/.env'):
    if line.startswith('BOLTZMANN_API_KEY='):
        key = line.strip().split('=',1)[1].strip().strip('"').strip("'")

BASE = 'https://nodeapis.boltzmann.co'

def attempt(body, qs_extra=True, label=''):
    url = f"{BASE}/api/result"
    if qs_extra:
        url += '?' + urllib.parse.urlencode({'apiToken': key})
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method='GET')
    req.add_header('Content-Type', 'application/json')
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            d = json.loads(r.read().decode())
            print(f"[{label}] {r.status} OK keys={list(d.keys())[:8]}")
            return d
    except urllib.error.HTTPError as e:
        print(f"[{label}] HTTP {e.code}: {e.read().decode()[:200]}")
    except Exception as e:
        print(f"[{label}] ERR {str(e)[:150]}")
    return None

# variants with known AntiBMPNN doc
variants = [
    ({'docId': '6af6b1203faf01920dce5b21', 'job_name': 'AntiBMPNN', 'apiToken': key}, 'body-token'),
    ({'collection': 'antibmpnn', 'docId': '6af6b1203faf01920dce5b21', 'job_name': 'AntiBMPNN', 'apiToken': key}, 'col-antibmpnn'),
    ({'collection': 'AntiBMPNN', 'docId': '6af6b1203faf01920dce5b21', 'job_name': 'AntiBMPNN', 'apiToken': key}, 'col-AntiBMPNN'),
    ({'collection': 'boltz_structure_prediction', 'docId': '6af6b1203faf01920dce5b21', 'job_name': 'AntiBMPNN', 'apiToken': key}, 'col-bsp'),
]
for body, label in variants:
    attempt(body, True, label)

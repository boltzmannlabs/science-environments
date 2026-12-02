import json, urllib.request, urllib.parse

key = None
for line in open('/home/boltzmann10/.sci/.env'):
    if line.startswith('BOLTZMANN_API_KEY='):
        key = line.strip().split('=',1)[1].strip().strip('"').strip("'")

BASE = 'https://nodeapis.boltzmann.co'

def attempt(body, label, method='GET', path='/api/result'):
    url = f"{BASE}{path}"
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method=method)
    req.add_header('Content-Type', 'application/json')
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            txt = r.read().decode()
            print(f"[{label}] {r.status} OK: {txt[:250]}")
            return json.loads(txt)
    except urllib.error.HTTPError as e:
        print(f"[{label}] HTTP {e.code}: {e.read().decode()[:200]}")
    except Exception as e:
        print(f"[{label}] ERR {str(e)[:150]}")
    return None

cols = ['antibmpnn','AntiBMPNN','anti_bmpnn','antibody_mpnn','boltz_antibmpnn']
for c in cols:
    attempt({'collection': c, 'docId': '6af6b1203faf01920dce5b21', 'job_name': 'AntiBMPNN', 'apiToken': key}, f'col:{c}')

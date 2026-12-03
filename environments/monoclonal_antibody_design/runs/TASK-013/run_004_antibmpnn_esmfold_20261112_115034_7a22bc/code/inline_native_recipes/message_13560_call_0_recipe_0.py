import json, urllib.request

key = None
for line in open('/home/boltzmann10/.sci/.env'):
    if line.startswith('BOLTZMANN_API_KEY='):
        key = line.strip().split('=',1)[1].strip().strip('"').strip("'")

BASE = 'https://nodeapis.boltzmann.co'
body = {'docId': '6af6b1203faf01920dce5b21', 'job_name': 'AntiBMPNN'}
req = urllib.request.Request(f"{BASE}/api/result", data=json.dumps(body).encode(), method='GET')
req.add_header('Content-Type', 'application/json')
req.add_header('Authorization', f'Bearer {key}')
try:
    with urllib.request.urlopen(req, timeout=45) as r:
        out = r.read().decode()
        print("STATUS", r.status, "len", len(out))
        d = json.loads(out)
        print("top keys:", list(d.keys()))
        print(json.dumps(d, indent=1)[:800])
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode()[:300])
except Exception as e:
    print("ERR", str(e)[:300])

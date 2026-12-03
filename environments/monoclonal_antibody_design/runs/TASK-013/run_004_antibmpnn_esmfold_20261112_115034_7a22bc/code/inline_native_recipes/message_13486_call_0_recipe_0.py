import json, urllib.request

key = None
for line in open('/home/boltzmann10/.sci/.env'):
    if line.startswith('BOLTZMANN_API_KEY='):
        key = line.strip().split('=',1)[1].strip().strip('"').strip("'")

BASE = 'https://nodeapis.boltzmann.co'
# memory: GET /api/result with JSON body {docId, job_name}; urllib Request(method="GET", data=body)
body = {'docId': '6af6b1203faf01920dce5b21', 'job_name': 'AntiBMPNN', 'apiToken': key}
req = urllib.request.Request(f"{BASE}/api/result", data=json.dumps(body).encode(), method='GET')
req.add_header('Content-Type', 'application/json')
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        out = r.read().decode()
        print("status", r.status)
        d = json.loads(out)
        # print only summary
        def summ(o, depth=0):
            if isinstance(o, dict):
                for k,v in o.items():
                    if isinstance(v,(dict,list)) and depth<2: print(' '*depth*2+k+':'); summ(v,depth+1)
                    else: print(' '*depth*2+f"{k}: {str(v)[:120]}")
            elif isinstance(o, list):
                print(' '*depth*2+f"[list len {len(o)}] first: {str(o[0])[:150] if o else ''}")
        summ(d)
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode()[:400])
except Exception as e:
    print("ERR", str(e)[:300])

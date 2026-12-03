import json, urllib.request, urllib.error
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
body = json.dumps({"docId": "6af87c88d29658acc304e3e3", "job_name": "Prodigy"}).encode()
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body,
                             headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"}, method="GET")
try:
    with urllib.request.urlopen(req, timeout=120) as r:
        d = json.loads(r.read())
    print("status:", d.get("status"))
    print(json.dumps(d, indent=1)[:800])
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode()[:300])

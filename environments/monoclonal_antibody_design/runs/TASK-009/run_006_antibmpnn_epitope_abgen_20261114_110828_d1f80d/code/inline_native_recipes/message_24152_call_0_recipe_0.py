import json, urllib.request
env={}
for ln in open("/home/boltzmann10/.sci/.env"):
    if ln.startswith("BOLTZMANN_API_KEY"): env["k"]=ln.split("=",1)[1].strip().strip('"').strip("'")
KEY=env["k"]
for endpoint in ("https://nodeapis.boltzmann.co/api/jobs", "https://nodeapis.boltzmann.co/api/list-jobs", "https://nodeapis.boltzmann.co/api/my-jobs"):
    try:
        req = urllib.request.Request(endpoint, headers={"Authorization": f"Bearer {KEY}"})
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read())
        print(endpoint, "->", json.dumps(d)[:800]); break
    except Exception as e:
        print(endpoint, "fail:", str(e)[:100])

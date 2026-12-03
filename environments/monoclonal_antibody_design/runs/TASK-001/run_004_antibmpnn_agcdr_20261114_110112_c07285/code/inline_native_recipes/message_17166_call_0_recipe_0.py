import json, urllib.request, urllib.error, time
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
def fetch(doc):
    body = json.dumps({"docId": doc, "job_name": "Boltz2"}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body,
                                 headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read()), None
    except urllib.error.HTTPError as e:
        return None, "http %s: %s" % (e.code, e.read().decode()[:150])
# poll the first candidate with backoff until it leaves 404 (job registered) and reaches terminal state
doc = "6af87767239a6b9f38beba67"
for i in range(40):
    d, err = fetch(doc)
    if d is not None:
        print("poll", i, "keys:", sorted(d.keys())[:8])
        print(json.dumps(d, default=str)[:400])
        break
    print("poll", i, err)
    time.sleep(30)

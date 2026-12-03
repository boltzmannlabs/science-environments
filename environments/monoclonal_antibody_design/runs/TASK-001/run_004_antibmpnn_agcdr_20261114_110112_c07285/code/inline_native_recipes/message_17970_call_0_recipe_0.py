import json, urllib.request, urllib.error, time
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
doc = json.load(open("prodigy_retry_ref.json"))["doc"]
for i in range(30):
    body = json.dumps({"docId": doc, "job_name": "Prodigy"}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body,
                                 headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            d = json.loads(r.read())
        print("status:", d.get("status"))
        print(json.dumps(d.get("OutputData", {}), indent=1)[:600])
        break
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:200]
        if "failed" in msg:
            print("FAILED:", msg); break
        print(i, "running...")
        time.sleep(30)

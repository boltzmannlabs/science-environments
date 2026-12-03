import json, urllib.request, urllib.error, time
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
def status(doc):
    body = json.dumps({"docId": doc, "job_name": "Boltz2"}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body,
                                 headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return {"http_error": e.code}
doc = "6af87767239a6b9f38beba67"
d = status(doc)
def summarize(d):
    if "http_error" in d: return "http %s" % d["http_error"]
    keys = list(d.keys())
    st = d.get("status") or d.get("OutputData", {}).get("status")
    return "keys=%s status=%s" % (keys[:6], st)
print(summarize(d))

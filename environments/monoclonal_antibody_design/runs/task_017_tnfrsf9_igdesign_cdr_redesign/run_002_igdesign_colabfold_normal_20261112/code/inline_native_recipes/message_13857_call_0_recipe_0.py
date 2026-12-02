from sci_tools import terminal
out = terminal('''/home/boltzmann10/anaconda3/bin/python - <<'EOF'
import json, urllib.request
KEY = None
for line in open("/home/boltzmann10/.sci/.env"):
    if line.startswith("BOLTZMANN_API_KEY="):
        KEY = line.split("=",1)[1].strip()
body = json.dumps({"docId": "6af6bacbd9fa23e54d2e4061", "job_name": "Multimer_Structure_Prediction"}).encode()
req = urllib.request.Request(f"https://nodeapis.boltzmann.co/api/result?apiToken={KEY}", data=body, method="GET", headers={"Content-Type":"application/json"})
try:
    r = urllib.request.urlopen(req, timeout=60)
    d = json.loads(r.read())
    print("status:", d.get("status"))
    print("links:", len((d.get("OutputData") or {}).get("outputFilePath", {}).get("download_link", [])))
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read()[:300])
EOF''', timeout=90)
print(out["output"])

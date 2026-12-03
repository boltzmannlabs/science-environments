import json, urllib.request

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
H = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

body = json.dumps({"docId": "6af6f7909850a93adf6796e8", "job_name": "Boltz2"}).encode()
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET", headers=H)
try:
    with urllib.request.urlopen(req, timeout=120) as r:
        res = json.load(r)
    out = res.get("OutputData")
    print("hcdr123_002:", "done" if (out and out.get("pdb_zip")) else "pending")
except Exception as e:
    print("hcdr123_002 pending/error:", str(e)[:100])
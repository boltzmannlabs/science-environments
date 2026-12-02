import json, urllib.request

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
H = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

def fetch(doc):
    body = json.dumps({"docId": doc, "job_name": "Boltz2"}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET", headers=H)
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)

pending = {
 "task014_hcdr3_002": "6af6f78ad29658acc3049e16",
 "task014_hcdr3_003": "6af6f5b8239a6b9f38be6e26",
 "task014_hcdr123_000": "6af6f5da445ae94313c34858",
 "task014_hcdr123_001": "6af6f5f1445ae94313c34889",
 "task014_hcdr123_002": "6af6f7909850a93adf6796e8",
}
for name, doc in pending.items():
    try:
        res = fetch(doc)
        out = res.get("OutputData")
        print(name, "done" if (out and out.get("pdb_zip")) else "still pending")
    except Exception as e:
        print(name, "pending/error:", str(e)[:80])
import json, os, urllib.request, zipfile, io, time

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
H = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

def api(url, body=None, method=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method or ("GET" if data is None else "POST"), headers=H)
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)

jobs = {
 "reference": "6af6f0e59030bff416443b5c",      # downloaded already
 "task014_hcdr3_000": "6af6f5759030bff416443c4b",
 "task014_hcdr3_001": "6af6f5919de6b44b075d39bb",
 "task014_hcdr3_002": "6af6f78ad29658acc3049e16",   # v2 corrected
 "task014_hcdr3_003": "6af6f5b8239a6b9f38be6e26",
 "task014_hcdr3_004": "6af6f5c8d29658acc3049dc7",   # FXI typo - unusable
 "task014_hcdr123_000": "6af6f5da445ae94313c34858",
 "task014_hcdr123_001": "6af6f5f1445ae94313c34889",
 "task014_hcdr123_002": "6af6f7909850a93adf6796e8", # v2 corrected
 "stray_vh_only": "6af6f4d2d29658acc3049d85",       # waste, cost record only
}

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"

status = {}
for name, doc in jobs.items():
    try:
        res = api("https://nodeapis.boltzmann.co/api/result", {"docId": doc, "job_name": "Boltz2"})
        out = res.get("OutputData")
        if out and out.get("pdb_zip"):
            status[name] = "done"
        else:
            status[name] = f"pending: {json.dumps(res)[:120]}"
    except Exception as e:
        status[name] = f"error: {str(e)[:120]}"
print(json.dumps(status, indent=1))
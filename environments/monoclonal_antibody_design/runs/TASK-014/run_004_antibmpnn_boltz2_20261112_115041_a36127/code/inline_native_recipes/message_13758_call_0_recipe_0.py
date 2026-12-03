import json, urllib.request

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
HEADERS = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

body = json.dumps({"docId": "6af6b5d48899a3fb40e077b2", "job_name": "Boltz2"}).encode()
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET", headers=HEADERS)
with urllib.request.urlopen(req, timeout=90) as r:
    res = json.load(r)

def walk(d, prefix=""):
    if isinstance(d, dict):
        for k, v in d.items():
            if isinstance(v, (dict, list)):
                walk(v, f"{prefix}.{k}")
            else:
                s = str(v)
                print(f"{prefix}.{k} = {s[:100]}")
    elif isinstance(d, list):
        for i, v in enumerate(d[:3]):
            walk(v, f"{prefix}[{i}]")

walk(res)
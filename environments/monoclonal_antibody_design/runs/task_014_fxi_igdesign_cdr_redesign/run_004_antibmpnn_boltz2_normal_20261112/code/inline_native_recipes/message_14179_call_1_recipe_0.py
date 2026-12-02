import json, urllib.request, zipfile, io

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
HEADERS = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

body = json.dumps({"docId": "6af6b5d48899a3fb40e077b2", "job_name": "Boltz2"}).encode()
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET", headers=HEADERS)
with urllib.request.urlopen(req, timeout=90) as r:
    res = json.load(r)
out = res["OutputData"]
for k in ("zip_path", "csv_path"):
    dl = out[k]["download_link"]
    link = dl[0] if isinstance(dl, list) else dl
    with urllib.request.urlopen(link, timeout=120) as r:
        data = r.read()
    if k == "zip_path":
        zf = zipfile.ZipFile(io.BytesIO(data))
        print("outputs.zip contents:", zf.namelist()[:20])
        zf.extractall("/home/boltzmann10/.sci/cache/scratch/boltz2_ref_outputs")
    else:
        print("paths.csv:")
        print(data.decode()[:800])
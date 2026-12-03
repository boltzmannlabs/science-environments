import json, os, urllib.request, zipfile, io

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
HEADERS = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
registry = json.load(open(f"{ROOT}/boltz2_doc_ids.json"))

def api(url, body=None):
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, method="GET", headers=HEADERS)
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)

DEST = "/home/boltzmann10/.sci/cache/scratch/boltz2_confidence"
os.makedirs(DEST, exist_ok=True)
conf = {}
for name, doc_id in registry.items():
    out = f"{DEST}/{name}"
    os.makedirs(out, exist_ok=True)
    res = api("https://nodeapis.boltzmann.co/api/result", {"docId": doc_id, "job_name": "Boltz2"})
    dl = res["OutputData"]["zip_path"]["download_link"]
    link = dl[0] if isinstance(dl, list) else dl
    with urllib.request.urlopen(link, timeout=180) as r:
        zbytes = r.read()
    zf = zipfile.ZipFile(io.BytesIO(zbytes))
    members = [n for n in zf.namelist() if "confidence_" in n and n.endswith(".json")]
    zf.extractall(out, members=members)
    cf = json.load(open(f"{out}/{members[0]}"))
    conf[name] = cf
    print(f"{name:24s} plddt={cf.get('plddt', 0):.3f} ptm={cf.get('ptm', 0):.3f} iptm={cf.get('iptm', 0):.3f} keys={sorted(cf.keys())[:6]}")

json.dump(conf, open(f"{DEST}/confidence_summary.json", "w"), indent=1)
print("\nsaved", len(conf), "confidence files")
import os, json, urllib.request, zipfile, io

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
print("key found:", bool(key), "len", len(key) if key else 0)

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
registry = json.load(open(f"{ROOT}/boltz2_doc_ids.json"))
DEST = f"{ROOT}/boltz2_structures"
os.makedirs(DEST, exist_ok=True)

def fetch_result(doc_id):
    body = json.dumps({"docId": doc_id, "job_name": "Boltz2"}).encode()
    req = urllib.request.Request(
        f"https://nodeapis.boltzmann.co/api/result?apiToken={key}",
        data=body, method="GET",
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

ok, fail = [], []
for name, doc_id in registry.items():
    if name == "task014_hcdr3_004":
        continue
    try:
        res = fetch_result(doc_id)
        dl = res["pdb_zip"]["download_link"]
        link = dl[0] if isinstance(dl, list) else dl
        with urllib.request.urlopen(link, timeout=120) as r:
            data = r.read()
        zf = zipfile.ZipFile(io.BytesIO(data))
        pdbs = [n for n in zf.namelist()]
        zf.extractall(os.path.join(DEST, name))
        ok.append(name)
        print(f"{name}: {len(data)//1024}KB, n_files={len(pdbs)}, sample={pdbs[:2]}")
    except Exception as e:
        fail.append(name)
        print(f"{name}: FAIL {e!r}")

print(f"\nok={len(ok)} fail={len(fail)} {fail}")
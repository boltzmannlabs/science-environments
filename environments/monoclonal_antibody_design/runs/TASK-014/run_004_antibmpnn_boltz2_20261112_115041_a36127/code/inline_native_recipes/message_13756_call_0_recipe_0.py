import json, os, urllib.request, zipfile, io

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")

HEADERS = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
registry = json.load(open(f"{ROOT}/boltz2_doc_ids.json"))
DEST = f"{ROOT}/boltz2_structures"
os.makedirs(DEST, exist_ok=True)

def api_json(url, body=None, method="GET"):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)

ok, fail = [], []
for name, doc_id in registry.items():
    if name == "task014_hcdr3_004":
        continue
    try:
        res = api_json("https://nodeapis.boltzmann.co/api/result",
                       {"docId": doc_id, "job_name": "Boltz2"})
        dl = res["pdb_zip"]["download_link"]
        link = dl[0] if isinstance(dl, list) else dl
        with urllib.request.urlopen(link, timeout=180) as r:
            zbytes = r.read()
        zf = zipfile.ZipFile(io.BytesIO(zbytes))
        names = zf.namelist()
        zf.extractall(os.path.join(DEST, name))
        ok.append((name, len(zbytes), names[:4]))
        print(f"OK {name}: {len(zbytes)//1024}KB files={names[:4]}")
    except Exception as e:
        fail.append((name, repr(e)[:120]))
        print(f"FAIL {name}: {e!r}")

print(f"\nDownloaded {len(ok)}/10, failures: {len(fail)}")
json.dump({"ok": [n for n, _, _ in ok], "fail": fail}, open(f"{DEST}/download_summary.json", "w"), indent=1)
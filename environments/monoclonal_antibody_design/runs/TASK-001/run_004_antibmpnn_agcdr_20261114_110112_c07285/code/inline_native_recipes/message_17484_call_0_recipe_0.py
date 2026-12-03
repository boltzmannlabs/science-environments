import json, urllib.request, urllib.error, time, os
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
INP = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs"
sub = json.load(open(INP + "/boltz2_submissions.json"))
def fetch(doc):
    body = json.dumps({"docId": doc, "job_name": "Boltz2"}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body,
                                 headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"}, method="GET")
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())
for cid, s in sub.items():
    doc = s.get("docId") or s.get("doc_id")
    dest = os.path.join(INP, "boltz2_candidates", cid)
    os.makedirs(dest, exist_ok=True)
    have = all(os.path.exists(os.path.join(dest, f)) for f in ("pdbs_outputs.zip", "paths.csv", "outputs.zip"))
    if have:
        print(cid, "already complete"); continue
    d = fetch(doc)
    assert d.get("status") == "Success", (cid, d.get("status"))
    for art in ("pdb_zip", "csv_path", "zip_path"):
        a = d["OutputData"].get(art)
        if not a: continue
        fn = os.path.join(dest, os.path.basename(a["path"]))
        urllib.request.urlretrieve(a["download_link"][0], fn)
        print("saved", cid, os.path.basename(fn), os.path.getsize(fn))
print("ALL CANDIDATE ARTIFACTS SAVED")

import json, urllib.request, urllib.error, time, os
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
INP = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs"
sub = json.load(open(INP + "/boltz2_submissions.json"))
def fetch(doc):
    body = json.dumps({"docId": doc, "job_name": "Boltz2"}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body,
                                 headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read()), None
    except urllib.error.HTTPError as e:
        return None, e.read().decode()[:200]
pending = {cid: (d.get("docId") or d.get("doc_id")) for cid, d in sub.items()}
done = {}
for round in range(60):
    for cid in list(pending):
        d, err = fetch(pending[cid])
        if d is not None and d.get("status") == "Success":
            done[cid] = d
            del pending[cid]
            print(round, cid, "Success")
        elif d is not None and d.get("status") not in (None, "running", "Success"):
            print(round, cid, "status:", d.get("status")); 
    if not pending:
        break
    time.sleep(60)
print("done:", sorted(done), "pending:", sorted(pending))
# download artifacts for each finished job
for cid, d in done.items():
    dest = os.path.join(INP, "boltz2_candidates", cid)
    os.makedirs(dest, exist_ok=True)
    for art in ("pdb_zip", "csv_path", "zip_path"):
        a = d["OutputData"].get(art)
        if not a:
            continue
        fn = os.path.join(dest, os.path.basename(a["path"]))
        if not os.path.exists(fn):
            urllib.request.urlretrieve(a["download_link"][0], fn)
            print("saved", fn, os.path.getsize(fn))
json.dump({cid: {"time_taken": d.get("time_taken"), "status": d.get("status")} for cid, d in done.items()},
          open(os.path.join(INP, "boltz2_candidates", "summary.json"), "w"), indent=2)
print("ALL DONE" if not pending else "STILL PENDING: %s" % sorted(pending))

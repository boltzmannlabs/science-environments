import json, urllib.request, urllib.error, os, time
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
INP = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs"
payloads = json.load(open(INP + "/boltz2_payloads.json"))
sub_file = INP + "/boltz2_submissions.json"
submitted = json.load(open(sub_file)) if os.path.exists(sub_file) else {}
for p in payloads[1:]:
    cid = p["candidate_id"]
    if cid in submitted:
        continue
    body = json.dumps({"experimentData": p["experiment_data"], "job_name": "Boltz2",
                       "experimentName": "Boltz-2 task001 cand %s" % cid}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/submit-job", data=body,
                                 headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            d = json.loads(r.read())
        submitted[cid] = d
        json.dump(submitted, open(sub_file, "w"), indent=2)
        print(cid, "->", (d.get("docId") or d.get("doc_id") or json.dumps(d)[:150]))
    except urllib.error.HTTPError as e:
        print(cid, "FAILED HTTP", e.code, e.read().decode()[:200])
        break
    time.sleep(2)
print("submitted so far:", len(submitted))

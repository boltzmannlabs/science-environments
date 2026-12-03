import json, os, time, urllib.request, urllib.error
KEY = [l.split("=",1)[1].strip() for l in open("/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env") if l.startswith("BOLTZMANN_API_KEY")][0]
BASE = "https://nodeapis.boltzmann.co"
INP = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs"
R2 = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_002_agcdr_backbone"
os.makedirs(R2 + "/inputs", exist_ok=True)
os.makedirs(R2 + "/logs", exist_ok=True)
state_f = R2 + "/inputs/agcdr_state.json"
state = json.load(open(state_f)) if os.path.exists(state_f) else {}

def upload(path):
    boundary = "----sciboundary7MA4YWxkTrZu0gW"
    payload = open(path, "rb").read()
    body = (("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"%s\"\r\nContent-Type: application/octet-stream\r\n\r\n" % (boundary, os.path.basename(path))).encode() + payload + ("\r\n--%s--\r\n" % boundary).encode())
    req = urllib.request.Request(BASE + "/api/fileUpload", data=body, headers={"Authorization": "[REDACTED]" + KEY, "Content-Type": "multipart/form-data; boundary=" + boundary})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())["fileDetails"]["folderPath"]

def api(path_, body=None, method=None, timeout=120):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path_, data=data, headers={"Authorization": "[REDACTED]" + KEY, "Content-Type": "application/json"}, method=method or ("POST" if data else "GET"))
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read()) if r.length else {}
    except urllib.error.HTTPError as e:
        try: return {"http_error": e.code, "body": e.read().decode()[:400]}
        except Exception: return {"http_error": e.code}

if not state.get("ab_folder"):
    state["ab_folder"] = upload(INP + "/antibody_fv.pdb"); print("ab uploaded:", state["ab_folder"])
if not state.get("ag_folder"):
    state["ag_folder"] = upload(INP + "/antigen_her2.pdb"); print("ag uploaded:", state["ag_folder"])
json.dump(state, open(state_f, "w"), indent=2)

if not state.get("doc"):
    d = api("/api/submit-job", {"experimentData": {"antibody_pdb_path": state["ab_folder"], "antigen_pdb_path": state["ag_folder"], "num_samples": 20, "num_steps": 50},
                                "job_name": "agcdr_diff", "experimentName": "agcdr task001 run_002"})
    print("submit:", str(d)[:300])
    if not d.get("http_error"):
        state["doc"] = d.get("docId") or d.get("doc_id")
        json.dump(state, open(state_f, "w"), indent=2)

doc = state.get("doc")
if doc:
    for i in range(60):
        d = api("/api/result", {"docId": doc, "job_name": "agcdr_diff"}, method="GET")
        if d.get("status") == "Success":
            od = d.get("OutputData", {})
            print("Success. OutputData keys:", list(od.keys()) if isinstance(od, dict) else od)
            if isinstance(od, dict):
                for k, art in od.items():
                    if isinstance(art, dict) and art.get("download_link"):
                        fn = os.path.join(R2, "inputs", os.path.basename(art["path"]))
                        urllib.request.urlretrieve(art["download_link"][0], fn)
                        print("saved", fn, os.path.getsize(fn))
            state["final"] = "Success"; json.dump(state, open(state_f, "w"), indent=2)
            break
        elif "failed" in str(d.get("body", "")):
            print("FAILED:", str(d)[:300]); state["final"] = "failed"; json.dump(state, open(state_f, "w"), indent=2); break
        else:
            if i % 5 == 0: print(i, "polling...", str(d.get("body", d.get("status")))[:80])
            time.sleep(45)
print("state:", json.dumps(state))

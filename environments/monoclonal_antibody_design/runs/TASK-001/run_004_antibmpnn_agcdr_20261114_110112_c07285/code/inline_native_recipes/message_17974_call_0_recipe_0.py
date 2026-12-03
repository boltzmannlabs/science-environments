# Stage 5b: upload flat zips + submit all 9, then poll + download (fresh state file)
import json, os, time, urllib.request, urllib.error
KEY = [l.split("=",1)[1].strip() for l in open("/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env") if l.startswith("BOLTZMANN_API_KEY")][0]
INP = "inputs"
BASE = "https://nodeapis.boltzmann.co"
STATE_F = INP + "/prodigy_state_v2.json"
state = json.load(open(STATE_F)) if os.path.exists(STATE_F) else {}

def api(path, body=None, method=None, timeout=120):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data,
                                 headers={"Authorization": "[REDACTED]" + KEY, "Content-Type": "application/json"},
                                 method=method or ("POST" if data else "GET"))
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read()) if r.length else {}
    except urllib.error.HTTPError as e:
        try: return {"http_error": e.code, "body": e.read().decode()[:300]}
        except Exception: return {"http_error": e.code}

for cid in ["REFERENCE"] + ["T001-C%03d" % i for i in range(1, 9)]:
    zpath = INP + "/prodigy_flat/%s_flat.zip" % cid
    st = state.setdefault(cid, {"attempts": 0})
    if st.get("final"): continue
    if not st.get("folder"):
        boundary = "----sciboundary7MA4YWxkTrZu0gW"
        payload = open(zpath, "rb").read()
        body = (("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"%s\"\r\nContent-Type: application/zip\r\n\r\n" % (boundary, os.path.basename(zpath))).encode() + payload + ("\r\n--%s--\r\n" % boundary).encode())
        req = urllib.request.Request(BASE + "/api/fileUpload", data=body, headers={"Authorization": "[REDACTED]" + KEY, "Content-Type": "multipart/form-data; boundary=" + boundary})
        with urllib.request.urlopen(req, timeout=300) as r:
            d = json.loads(r.read())
        st["folder"] = d["fileDetails"]["folderPath"]
        json.dump(state, open(STATE_F, "w"), indent=2)
    if not st.get("doc"):
        d = api("/api/submit-job", {"experimentData": {"input_path": st["folder"], "chain_list": []},
                                    "job_name": "Prodigy", "experimentName": "Prodigy task001 %s flat" % cid})
        st["attempts"] += 1
        if d.get("http_error"):
            print(cid, "SUBMIT FAIL", d); continue
        st["doc"] = d.get("docId") or d.get("doc_id")
        json.dump(state, open(STATE_F, "w"), indent=2)
        print(cid, "submitted", st["doc"])

for round in range(60):
    if all(s.get("final") for s in state.values()): break
    for cid, st in state.items():
        if st.get("final") or not st.get("doc"): continue
        d = api("/api/result", {"docId": st["doc"], "job_name": "Prodigy"}, method="GET")
        if d.get("status") == "Success":
            st["final"] = "Success"
            dest = os.path.join(INP, "prodigy", cid); os.makedirs(dest, exist_ok=True)
            for art_name, art in (d.get("OutputData", {}).items() if isinstance(d.get("OutputData"), dict) else []):
                if isinstance(art, dict) and art.get("download_link"):
                    fn = os.path.join(dest, os.path.basename(art["path"]))
                    urllib.request.urlretrieve(art["download_link"][0], fn)
                    print("saved", cid, os.path.basename(fn), os.path.getsize(fn))
        elif d.get("http_error") == 404 and isinstance(d.get("body"), str) and "running" in d.get("body", ""):
            pass
        elif "failed" in str(d.get("body", "")) or d.get("status") == "failed":
            st["final"] = "failed: " + str(d.get("body", d.get("status")))[:150]
            print(cid, st["final"])
    json.dump(state, open(STATE_F, "w"), indent=2)
    if not all(s.get("final") for s in state.values()):
        time.sleep(45)
print({c: s.get("final") for c, s in state.items()})

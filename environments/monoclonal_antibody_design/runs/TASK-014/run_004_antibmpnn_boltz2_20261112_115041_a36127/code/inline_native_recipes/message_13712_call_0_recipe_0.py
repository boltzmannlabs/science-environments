import json, urllib.request, urllib.error

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")

doc = "6af6b5d48899a3fb40e077b2"

def attempt(label, body_dict):
    body = json.dumps(body_dict).encode()
    req = urllib.request.Request(
        f"https://nodeapis.boltzmann.co/api/result?apiToken={key}",
        data=body, method="GET",
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
            print(label, "OK", str(data)[:200])
            return data
    except urllib.error.HTTPError as e:
        print(label, "->", e.code, e.read().decode()[:120])
    except Exception as e:
        print(label, "-> OTHER", repr(e))

attempt("coll=path", {"docId": doc, "job_name": "Boltz2", "collection": "Boltz2/boltz_structure_prediction"})
attempt("coll+jobname", {"docId": doc, "job_name": "Boltz2", "collection": "boltz-structure-prediction"})
attempt("jobName-camel", {"docId": doc, "jobName": "Boltz2"})
attempt("no-jobname", {"docId": doc})
attempt("id-not-docId", {"id": doc, "job_name": "Boltz2"})
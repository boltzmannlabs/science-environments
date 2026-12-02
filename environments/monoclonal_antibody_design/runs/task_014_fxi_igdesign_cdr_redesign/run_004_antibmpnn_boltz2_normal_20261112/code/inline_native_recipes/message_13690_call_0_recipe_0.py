import json, urllib.request, urllib.error

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")

def try_body(body_dict, label):
    body = json.dumps(body_dict).encode()
    req = urllib.request.Request(
        f"https://nodeapis.boltzmann.co/api/result?apiToken={key}",
        data=body, method="GET",
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
            print(label, "->", "OK", str(data)[:150])
            return data
    except urllib.error.HTTPError as e:
        print(label, "->", e.code, e.read().decode()[:200])
    except Exception as e:
        print(label, "-> OTHER", repr(e))

doc = "6af6b5d48899a3fb40e077b2"
try_body({"docId": doc, "job_name": "Boltz2", "collection": "Boltz2"}, "collection=Boltz2")
try_body({"docId": doc, "job_name": "Boltz2", "collection": "boltz_structure_prediction"}, "collection=boltz_structure_prediction")
try_body({"docId": doc, "job_name": "Boltz2", "collection": "results"}, "collection=results")
try_body({"docId": doc, "job_name": "Boltz2", "collection": "experiments"}, "collection=experiments")
import json, urllib.request, urllib.error

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")

doc = "6af6b5d48899a3fb40e077b2"

def attempt(label, url, body=None, method="GET"):
    req = urllib.request.Request(url, data=body, method=method,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
            print(label, "OK", len(data), data[:200])
            return data
    except urllib.error.HTTPError as e:
        print(label, "->", e.code, e.read().decode()[:150])
    except Exception as e:
        print(label, "-> OTHER", repr(e))

# variant: docId as query param + no body
attempt("qp-docId", f"https://nodeapis.boltzmann.co/api/result?apiToken={key}&docId={doc}&job_name=Boltz2")
# variant: POST with body
attempt("post-body", f"https://nodeapis.boltzmann.co/api/result?apiToken={key}",
        body=json.dumps({"docId": doc, "job_name": "Boltz2"}).encode(), method="POST")
# variant: collection in query
attempt("qp-coll", f"https://nodeapis.boltzmann.co/api/result?apiToken={key}&collection=Boltz2&docId={doc}&job_name=Boltz2")
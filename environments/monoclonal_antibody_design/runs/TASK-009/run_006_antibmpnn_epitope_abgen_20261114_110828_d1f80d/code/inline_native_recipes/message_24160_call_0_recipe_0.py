# The submit response body was lost, but the platform keys results by experiment_name.
# Established fetch pattern: POST /api/result with docId. First try GET-status style by experiment name.
import json, urllib.request, urllib.error
env={}
for ln in open("/home/boltzmann10/.sci/.env"):
    if ln.startswith("BOLTZMANN_API_KEY"): env["k"]=ln.split("=",1)[1].strip().strip('"').strip("'")
KEY=env["k"]
def try_post(url, payload):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return {"http_error": e.code, "body": e.read().decode()[:200]}
    except Exception as e:
        return {"error": str(e)[:120]}
for payload in (
    {"experiment_name": "task009_trem2_corrEpitope_s1_cand30_boltz2"},
    {"job_name": "task009_trem2_corrEpitope_s1_cand30_boltz2"},
    {"experiment_name": "task009_trem2_corrEpitope_s1_cand30_boltz2", "job_name": "Boltz2"},
):
    r = try_post("https://nodeapis.boltzmann.co/api/result", payload)
    print(payload.get("job_name"), json.dumps(r)[:300])
    if isinstance(r, dict) and not r.get("http_error") and not r.get("error"):
        break

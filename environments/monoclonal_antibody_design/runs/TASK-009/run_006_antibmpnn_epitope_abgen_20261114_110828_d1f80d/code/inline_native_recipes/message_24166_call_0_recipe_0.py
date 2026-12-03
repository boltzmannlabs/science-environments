# GET /api/result keyed by docId. To recover the lost s1 docId without resubmitting:
# query result for experiment-name-keyed GET variants the platform exposes.
import json, urllib.request, urllib.error
env={}
for ln in open("/home/boltzmann10/.sci/.env"):
    if ln.startswith("BOLTZMANN_API_KEY"): env["k"]=ln.split("=",1)[1].strip().strip('"').strip("'")
KEY=env["k"]
name="task009_trem2_corrEpitope_s1_cand30_boltz2"
for q in (f"?experiment_name={name}&job_name=Boltz2", f"?jobName={name}", f"?name={name}", f"?experiment={name}"):
    url="https://nodeapis.boltzmann.co/api/result"+q
    try:
        req=urllib.request.Request(url, headers={"Authorization": f"Bearer {KEY}"})
        with urllib.request.urlopen(req, timeout=30) as r:
            print(url, "->", r.read()[:300]); break
    except urllib.error.HTTPError as e:
        print(url, "HTTP", e.code, e.read().decode()[:80])
    except Exception as e:
        print(url, "err", str(e)[:80])

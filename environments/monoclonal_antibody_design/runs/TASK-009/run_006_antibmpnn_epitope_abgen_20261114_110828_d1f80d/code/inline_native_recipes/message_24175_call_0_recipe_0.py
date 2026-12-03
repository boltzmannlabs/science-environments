# try boltzmann_fetch_tool_log's documented collections by experiment_name lookup variants
import json, urllib.request, urllib.error
env={}
for ln in open("/home/boltzmann10/.sci/.env"):
    if ln.startswith("BOLTZMANN_API_KEY"): env["k"]=ln.split("=",1)[1].strip().strip('"').strip("'")
KEY=env["k"]
name="task009_trem2_corrEpitope_s1_cand30_boltz2"
def post(url, payload):
    req=urllib.request.Request(url, data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r: return r.read().decode()[:400]
    except urllib.error.HTTPError as e: return f"HTTP {e.code}: {e.read().decode()[:150]}"
    except Exception as e: return f"err {str(e)[:100]}"
# common find/query endpoints
for ep in ("https://nodeapis.boltzmann.co/api/find", "https://nodeapis.boltzmann.co/api/query",
           "https://nodeapis.boltzmann.co/api/search", "https://nodeapis.boltzmann.co/api/doc-by-name"):
    print(ep, "->", post(ep, {"experiment_name": name}))

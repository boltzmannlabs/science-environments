# Recover the accepted s1 job's docId by re-submitting is FORBIDDEN. Try the tool-log collection
# conventions: Boltz2 jobs earlier in this session produced doc IDs like 6afb60... via submit-job.
# The submit response shape: {docId, apiResponse:{status}}. The POST succeeded (no HTTPError),
# so the response was consumed but printed nothing before the crash. Check platform history via
# the user-profile boltzmann storage listing used previously (storage list API on collections).
import json, urllib.request, urllib.error
env={}
for ln in open("/home/boltzmann10/.sci/.env"):
    if ln.startswith("BOLTZMANN_API_KEY"): env["k"]=ln.split("=",1)[1].strip().strip('"').strip("'")
KEY=env["k"]
def get(url):
    req=urllib.request.Request(url, headers={"Authorization": f"Bearer {KEY}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r: return r.read().decode()[:500]
    except urllib.error.HTTPError as e: return f"HTTP {e.code}: {e.read().decode()[:120]}"
    except Exception as e: return f"err {str(e)[:80]}"
for ep in ("https://nodeapis.boltzmann.co/api/history", "https://nodeapis.boltzmann.co/api/submissions",
           "https://nodeapis.boltzmann.co/api/experiments", "https://nodeapis.boltzmann.co/api/status"):
    print(ep.split('/')[-1], "->", get(ep))

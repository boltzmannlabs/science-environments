# Check whether the ambiguous s17 job actually landed on the platform before deciding anything.
import sys, json, subprocess, os
sys.path.insert(0, "/home/boltzmann10/Agent-Scientist/plugins/boltzmann")
import importlib.util
spec = importlib.util.spec_from_file_location("nah", "/home/boltzmann10/Agent-Scientist/plugins/boltzmann/nodeapi_helpers.py")
nah = importlib.util.module_from_spec(spec); spec.loader.exec_module(nah)
try:
    tok = nah._resolve_token(None)
    print("token resolved:", bool(tok))
except Exception as e:
    print("token resolve failed:", e); tok=None
# list recent experiment docs for this conversation/user — try fetch_document search by name
try:
    import requests
    h=nah._auth_headers(tok)
    # try the generic result endpoint pattern for the experiment name
    r=requests.post(nah._FETCH_URL, json={"experiment_name":"task014_run001_boltz2_hcdr123_s17"}, headers=h, timeout=30)
    print("FETCH status:", r.status_code, "| body head:", r.text[:300])
except Exception as e:
    print("probe failed:", e)

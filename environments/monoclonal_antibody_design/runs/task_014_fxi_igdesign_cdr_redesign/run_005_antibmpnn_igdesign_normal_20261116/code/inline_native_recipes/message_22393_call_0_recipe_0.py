import sys
sys.path.insert(0, "/home/boltzmann10/Agent-Scientist")
from plugins.boltzmann import nodeapi_helpers as nah
import requests, re
tok = nah._resolve_token(None)
h = nah._auth_headers(tok)
r = requests.post(nah._FETCH_URL, json={"experiment_name":"task014_run001_boltz2_hcdr123_s17"}, headers=h, timeout=30)
print("s17 probe:", r.status_code, r.text[:400])

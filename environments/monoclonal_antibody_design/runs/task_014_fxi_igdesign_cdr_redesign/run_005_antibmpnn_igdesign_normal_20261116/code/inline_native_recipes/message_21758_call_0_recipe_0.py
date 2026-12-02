import sys, importlib.util, requests
spec = importlib.util.spec_from_file_location("nah", "/home/boltzmann10/Agent-Scientist/plugins/boltzmann/nodeapi_helpers.py")
nah = importlib.util.module_from_spec(spec); spec.loader.exec_module(nah)
tok = nah._resolve_token(None)
h = nah._auth_headers(tok)
r = requests.post(nah._FETCH_URL, json={"experiment_name":"task014_run001_boltz2_hcdr123_s17"}, headers=h, timeout=30)
print("s17 probe status:", r.status_code)
print("body head:", r.text[:500])
# also check the 8 accepted jobs are visible with correct mapping
for name in ["task014_run001_boltz2_hcdr3_s02","task014_run001_boltz2_hcdr3_s15","task014_run001_boltz2_hcdr3_s16","task014_run001_boltz2_hcdr3_s11","task014_run001_boltz2_hcdr3_s01","task014_run001_boltz2_hcdr123_s02","task014_run001_boltz2_hcdr123_s01"]:
    r2 = requests.post(nah._FETCH_URL, json={"experiment_name":name}, headers=h, timeout=30)
    txt = r2.text
    # extract doc id if present
    import re
    m = re.search(r'[0-9a-f]{24}', txt)
    print(name, "->", r2.status_code, m.group(0) if m else txt[:120])

import json, urllib.request, urllib.error

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")

# Inspect the error body to see what the 400 is complaining about
body = json.dumps({"docId": "6af6b5d48899a3fb40e077b2", "job_name": "Boltz2"}).encode()
req = urllib.request.Request(
    f"https://nodeapis.boltzmann.co/api/result?apiToken={key}",
    data=body, method="GET",
    headers={"Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        print("OK", r.read()[:300])
except urllib.error.HTTPError as e:
    print("HTTP", e.code)
    print(e.read().decode()[:2000])
except Exception as e:
    print("OTHER", repr(e))
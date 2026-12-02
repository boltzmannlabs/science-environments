import json, os, urllib.request, urllib.error
key=""
for line in open(os.path.expanduser("~/.sci/.env")):
    if line.startswith("BOLTZMANN_API_KEY"): key=line.split("=",1)[1].strip().strip('"')
body=json.dumps({"docId":"6af33484b2d9f21f0dc8d50e","job_name":"epitope_abgen"}).encode()
req=urllib.request.Request("https://nodeapis.boltzmann.co/api/result",data=body,method="GET",headers={"Content-Type":"application/json","Authorization":f"Bearer {key}"})
try:
    with urllib.request.urlopen(req,timeout=60) as r: print(r.status, r.read().decode()[:300])
except urllib.error.HTTPError as e: print(e.code, e.read().decode()[:300])

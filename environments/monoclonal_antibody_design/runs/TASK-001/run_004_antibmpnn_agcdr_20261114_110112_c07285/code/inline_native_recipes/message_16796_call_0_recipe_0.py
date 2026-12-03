import json, urllib.request, os
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZ')][0]
body = json.dumps({"docId": "6af8461a9850a93adf67cb88", "job_name": "AntiBMPNN"}).encode()
req = urllib.request.Request("https://nodeapi.boltzmann.bio/api/result", data=body, headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"}, method="PUT")
try:
    with urllib.request.urlopen(req, timeout=120) as r:
        d = json.loads(r.read())
except urllib.error.HTTPError as e:
    # try POST/GET variants documented previously: JSON body GET
    req2 = urllib.request.Request("https://nodeapi.boltzmann.bio/api/result?docId=6af8461a9850a93adf67cb88&job_name=AntiBMPNN", headers={"Authorization": "[REDACTED]"+key})
    try:
        with urllib.request.urlopen(req2, timeout=120) as r:
            d = json.loads(r.read())
    except Exception as e2:
        print("both failed", e, e2); raise SystemExit
links = d["OutputData"]["output_path"]["download_link"]
url = links[0]
print("link ok, downloading...")
out = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs/antibmpnn_results.zip"
urllib.request.urlretrieve(url, out)
print("saved", out, os.path.getsize(out))

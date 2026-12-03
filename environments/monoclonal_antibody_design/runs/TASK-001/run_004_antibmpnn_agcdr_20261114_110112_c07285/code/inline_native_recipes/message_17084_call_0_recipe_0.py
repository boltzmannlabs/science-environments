import json, urllib.request, os
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
body = json.dumps({"docId": "6af8461a9850a93adf67cb88", "job_name": "AntiBMPNN"}).encode()
# GET with JSON body per recorded contract
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"}, method="GET")
with urllib.request.urlopen(req, timeout=120) as r:
    d = json.loads(r.read())
links = d["OutputData"]["output_path"]["download_link"]
out = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs/antibmpnn_results.zip"
urllib.request.urlretrieve(links[0], out)
print("saved", out, os.path.getsize(out), "bytes")

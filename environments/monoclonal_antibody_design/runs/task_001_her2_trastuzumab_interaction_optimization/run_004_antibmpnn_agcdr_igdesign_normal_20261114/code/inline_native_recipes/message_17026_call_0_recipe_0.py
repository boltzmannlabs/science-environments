import json, urllib.request, os
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
body = json.dumps({"docId": "6af84747445ae94313c3a9ae", "job_name": "Boltz2"}).encode()
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"}, method="GET")
with urllib.request.urlopen(req, timeout=120) as r:
    d = json.loads(r.read())
od = d["OutputData"]
dest = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs/boltz2_reference"
os.makedirs(dest, exist_ok=True)
for name in ("pdb_zip", "csv_path", "zip_path"):
    art = od.get(name)
    if not art: continue
    url = art["download_link"][0]
    fn = os.path.join(dest, os.path.basename(art["path"]))
    urllib.request.urlretrieve(url, fn)
    print("saved", fn, os.path.getsize(fn))
# also persist the raw result metadata (sans signatures)
dd = json.loads(json.dumps(d))
for name in ("pdb_zip","csv_path","zip_path"):
    if name in dd.get("OutputData", {}):
        dd["OutputData"][name]["download_link"] = ["<expired>"]
json.dump(dd, open(os.path.join(dest, "result_metadata.json"), "w"), indent=2)
print("metadata saved")

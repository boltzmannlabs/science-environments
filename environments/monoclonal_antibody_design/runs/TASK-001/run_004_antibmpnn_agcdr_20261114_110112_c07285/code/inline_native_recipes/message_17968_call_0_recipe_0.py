import json, urllib.request, urllib.error, os
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
INP = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs"
BASE = "https://nodeapis.boltzmann.co"
zpath = INP + "/boltz2_reference/pdbs_outputs.zip"
# fresh upload
boundary = "----sciboundary7MA4YWxkTrZu0gW"
with open(zpath, "rb") as f: payload = f.read()
body = (("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"%s\"\r\nContent-Type: application/zip\r\n\r\n" % (boundary, os.path.basename(zpath))).encode() + payload + ("\r\n--%s--\r\n" % boundary).encode())
req = urllib.request.Request(BASE + "/api/fileUpload", data=body, headers={"Authorization": "[REDACTED]"+key, "Content-Type": "multipart/form-data; boundary="+boundary})
with urllib.request.urlopen(req, timeout=300) as r:
    d = json.loads(r.read())
folder = d["fileDetails"]["folderPath"]
print("uploaded:", folder)
# submit with retry experiment name
body = json.dumps({"experimentData": {"input_path": folder, "chain_list": []}, "job_name": "Prodigy", "experimentName": "Prodigy task001 REFERENCE retry1"}).encode()
req = urllib.request.Request(BASE + "/api/submit-job", data=body, headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=120) as r:
    d = json.loads(r.read())
doc = d.get("docId") or d.get("doc_id")
print("submitted:", doc, d.get("message", ""))
json.dump({"folder": folder, "doc": doc}, open("/home/boltzmann10/.sci/cache/scratch/prodigy_retry_ref.json", "w"))

import json, urllib.request
data = json.load(open("rfdiffusion_proteinmpnn_result.json"))
url = data["OutputData"]["output_path"]["download_link"][0]
req = urllib.request.Request(url)
with urllib.request.urlopen(req, timeout=120) as r, open("rfantibody_result.zip","wb") as f:
    f.write(r.read())
print("downloaded", len(open("rfantibody_result.zip","rb").read()), "bytes")
print("full keys:", list(data["OutputData"].keys()))
print(json.dumps(data["OutputData"], indent=1)[:1500])

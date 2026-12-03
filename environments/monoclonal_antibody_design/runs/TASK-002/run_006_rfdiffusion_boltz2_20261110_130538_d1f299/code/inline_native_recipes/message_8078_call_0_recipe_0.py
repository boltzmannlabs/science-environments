import json, urllib.request
data = json.load(open("antibody_pred_result.json"))
url = data["OutputData"]["output_path"]["download_link"][0]
with urllib.request.urlopen(urllib.request.Request(url), timeout=120) as r, open("antibody_pred_result.zip","wb") as f:
    f.write(r.read())
print("downloaded", len(open("antibody_pred_result.zip","rb").read()))
print(json.dumps(data["OutputData"], indent=1)[:800])

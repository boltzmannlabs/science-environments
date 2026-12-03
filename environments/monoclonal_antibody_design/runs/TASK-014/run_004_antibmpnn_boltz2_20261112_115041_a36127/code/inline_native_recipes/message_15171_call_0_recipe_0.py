import json, os, urllib.request, zipfile, io

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
H = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"

body = json.dumps({"docId": "6af6f7909850a93adf6796e8", "job_name": "Boltz2"}).encode()
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET", headers=H)
with urllib.request.urlopen(req, timeout=120) as r:
    res = json.load(r)
out = res["OutputData"]
dest = f"{ROOT}/bench_run/complexes/task014_hcdr123_002"
os.makedirs(dest, exist_ok=True)
for kind in ("zip_path", "pdb_zip"):
    dl = out[kind]["download_link"]
    link = dl[0] if isinstance(dl, list) else dl
    with urllib.request.urlopen(link, timeout=180) as r:
        data = r.read()
    zipfile.ZipFile(io.BytesIO(data)).extractall(dest)
print("downloaded")
for i in (1, 2):
    cf = f"{dest}/boltz_outputs/boltz_results_{i}/predictions/{i}/confidence_{i}_model_0.json"
    c = json.load(open(cf))
    print(f"results_{i}: ptm={c['ptm']:.3f} iptm={c['iptm']:.3f} cplddt={c['complex_plddt']:.3f}")
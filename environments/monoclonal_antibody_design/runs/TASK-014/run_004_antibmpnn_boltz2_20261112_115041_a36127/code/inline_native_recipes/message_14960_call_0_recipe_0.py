import json, os, urllib.request, zipfile, io

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")
H = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"

def fetch(doc):
    body = json.dumps({"docId": doc, "job_name": "Boltz2"}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET", headers=H)
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)

done = {"task014_hcdr3_000": "6af6f5759030bff416443c4b",
        "task014_hcdr3_001": "6af6f5919de6b44b075d39bb",
        "stray_vh_only": "6af6f4d2d29658acc3049d85"}
for name, doc in done.items():
    dest = f"{ROOT}/bench_run/complexes/{name}"
    os.makedirs(dest, exist_ok=True)
    res = fetch(doc)
    out = res["OutputData"]
    for kind in ("zip_path", "pdb_zip"):
        dl = out[kind]["download_link"]
        link = dl[0] if isinstance(dl, list) else dl
        with urllib.request.urlopen(link, timeout=180) as r:
            data = r.read()
        zipfile.ZipFile(io.BytesIO(data)).extractall(dest)
    print(name, "downloaded")

# quick chain check on hcdr3_000
three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
import glob
for name in ("task014_hcdr3_000", "task014_hcdr3_001"):
    dest = f"{ROOT}/bench_run/complexes/{name}"
    for i in (1, 2):
        cf = f"{dest}/boltz_outputs/boltz_results_{i}/predictions/{i}/confidence_{i}_model_0.json"
        if os.path.exists(cf):
            c = json.load(open(cf))
            print(f"{name} results_{i}: ptm={c['ptm']:.3f} iptm={c['iptm']:.3f} cplddt={c['complex_plddt']:.3f}")
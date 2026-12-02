import json, os, urllib.request, zipfile, io

key = None
for line in open("/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env"):
    if line.strip().startswith("BOLTZMANN_API_KEY="):
        key = line.split("=", 1)[1].strip().strip('"').strip("'")

# fetch fresh result (also re-signs links)
body = json.dumps({"docId": "6af6f0e59030bff416443b5c", "job_name": "Boltz2"}).encode()
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET",
                             headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=90) as r:
    res = json.load(r)
out = res["OutputData"]

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
DEST = f"{ROOT}/bench_run/complexes/reference"
os.makedirs(DEST, exist_ok=True)

for kind in ("zip_path", "pdb_zip"):
    dl = out[kind]["download_link"]
    link = dl[0] if isinstance(dl, list) else dl
    with urllib.request.urlopen(link, timeout=180) as r:
        data = r.read()
    zf = zipfile.ZipFile(io.BytesIO(data))
    zf.extractall(DEST)
    print(kind, "->", len(zf.namelist()), "files")

# verify chains in the predicted PDB
import glob
pdbf = glob.glob(f"{DEST}/**/boltz_pdb/1_model_0.pdb", recursive=True)
conf = glob.glob(f"{DEST}/**/confidence_*.json", recursive=True)
print("pdb:", pdbf)
print("conf:", conf)
three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs = {}
for line in open(pdbf[0]):
    if line.startswith("ATOM") and line[12:16].strip() == "CA":
        ch, resn = line[21], line[17:20].strip()
        if resn in three:
            seqs.setdefault(ch, []).append(three[resn])
for ch, s in seqs.items():
    print(f"chain {ch}: {len(s)}aa  {s[:40]}...")
c = json.load(open(conf[0]))
print({k: c[k] for k in ("confidence_score", "ptm", "iptm", "protein_iptm", "complex_plddt")})
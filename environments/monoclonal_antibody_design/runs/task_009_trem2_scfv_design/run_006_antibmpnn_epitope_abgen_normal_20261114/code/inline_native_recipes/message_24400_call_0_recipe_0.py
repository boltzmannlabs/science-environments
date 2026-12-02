import csv, hashlib, json
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
T = "task_009_trem2_scfv_design"; RUN = "run_003_epitope_abgen_local"
RES = B / f"results/{T}/{RUN}"; ER = B / f"src/{T}/{RUN}/inputs/execution_records"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# check raw top_per_backbone for stale contacts
tb = json.loads((RES/"raw/top_per_backbone.json").read_text())
def find_contacts(o, path=""):
    hits = []
    if isinstance(o, dict):
        for k, v in o.items():
            if "contact" in k.lower(): hits.append((path+"/"+k, v))
            hits += find_contacts(v, path+"/"+k)
    elif isinstance(o, list):
        for i, v in enumerate(o): hits += find_contacts(v, f"{path}[{i}]")
    return hits
print("raw top_per_backbone contact fields:", find_contacts(tb) or "none")
inv_p = ER/"run_files.csv"
rows = list(csv.DictReader(open(inv_p)))
updated = 0
for r in rows:
    p = r["path"]
    fp = (B/p[1:]) if p.startswith("@") else (ER.parents[2]/p if False else (B/f"src/{T}/{RUN}")/p)
    try:
        if fp.is_file():
            h = sha(fp)
            if r["sha256"] and r["sha256"] != h:
                r["sha256"] = h; r["bytes"] = str(fp.stat().st_size); updated += 1
                print("refreshed:", p)
    except Exception as e:
        print("ERR", p, e)
with open(inv_p, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print("inventory rows updated:", updated)

import csv, json, hashlib, subprocess, re
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
outd = ROOT/"raw/seqq_v4"
germ = {}
for f in sorted(outd.glob("*_numbered.csv_*.csv")):
    rows = list(csv.DictReader(open(f)))
    if rows:
        r = rows[0]
        key = r["Id"]
        germ[key] = {"chain_type": r.get("chain_type"), "v_gene": r.get("v_gene"), "v_identity": float(r["v_identity"]) if r.get("v_identity") else None, "j_gene": r.get("j_gene"), "j_identity": float(r["j_identity"]) if r.get("j_identity") else None, "species": r.get("identity_species"), "source": f.name, "caller": "ANARCI 1.b (imgt scheme, --assign_germline --use_species human)"}
json.dump(germ, open(outd/"germline_calls.json","w"), indent=1)
print(json.dumps(germ, indent=0)[:1200])
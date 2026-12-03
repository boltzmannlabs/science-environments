#!/usr/bin/env python
"""s07: TC-05 Prodigy predicted binding dG on the identical structure set as TC-02.
Prodigy local CLI (anaconda base), default settings; chains all (Fv A,B + antigen C).
Outputs: raw/tc05/<ARM>_prodigy.txt, raw/tc05/summary.csv (version recorded).
"""
import json, os, csv, subprocess, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "raw", "tc05_v3"); os.makedirs(OUT, exist_ok=True)
PRODIGY = "/home/boltzmann10/anaconda3/bin/prodigy"
env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV")}
man = json.load(open(os.path.join(ROOT, "raw", "arms", "build_manifest_v2.json")))
ver = subprocess.run([PRODIGY, "--version"], capture_output=True, text=True, env=env).stdout.strip() or "unknown"
rows = []
for arm in man["arms"]:
    pdb = os.path.join(ROOT, "raw", "arms", f"{arm}_complex.pdb")
    r = subprocess.run([PRODIGY, pdb], capture_output=True, text=True, env=env)
    txt = r.stdout + ("\n" + r.stderr if r.returncode else "")
    open(os.path.join(OUT, f"{arm}_prodigy.txt"), "w").write(txt)
    dg = re.search(r"Predicted binding affinity \(kcal\.mol-1\):\s*([-+]?\d+\.?\d*)", txt)
    kd = re.search(r"Predicted dissociation constant \(M\) at 25\.0[^:]*:\s*([0-9.e\-+]+)", txt)
    nc = re.search(r"No\. of intermolecular contacts:\s*(\d+)", txt)
    val = float(dg.group(1)) if dg else None
    rows.append([arm, val, float(kd.group(1)) if kd else None, int(nc.group(1)) if nc else None, ver])
with open(os.path.join(OUT, "summary.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["arm","prodigy_dG_kcal_mol","predicted_KD_M_at_25C","intermolecular_contacts","version"]); w.writerows(rows)
import hashlib, os
inv = {"arms": {f"{a}_prodigy.txt": hashlib.sha256(open(os.path.join(OUT, f"{a}_prodigy.txt"), "rb").read()).hexdigest() for a, *_ in rows}, "summary": "summary.csv"}
json.dump(inv, open(os.path.join(OUT, "prodigy_inventory.json"), "w"), indent=1)
print(json.dumps({r[0]: r[1] for r in rows}))

import hashlib, os, csv
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
T = "task_013_c5_igdesign_cdr_redesign"
fig = f"benchmark/monoclonal_antibody_design/{T}/figures/workflow_results.png"
# find inventories referencing the benchmark figures
import subprocess
hits = subprocess.run(["grep","-rl","workflow_results.png",f"src/{T}"],capture_output=True,text=True).stdout.split()
for inv in hits:
    if not inv.endswith(".csv"): continue
    rows = list(csv.DictReader(open(inv)))
    fixed = 0
    for r in rows:
        if "workflow_results" in r["path"] and r["sha256"] != sha(r["path"]):
            r["sha256"] = sha(r["path"]); r["bytes"] = os.path.getsize(r["path"]); fixed += 1
    if fixed:
        with open(inv,"w",newline="") as f:
            w = csv.DictWriter(f, fieldnames=["path","role","bytes","sha256"]); w.writeheader(); w.writerows(rows)
    print(inv, "fixed", fixed)

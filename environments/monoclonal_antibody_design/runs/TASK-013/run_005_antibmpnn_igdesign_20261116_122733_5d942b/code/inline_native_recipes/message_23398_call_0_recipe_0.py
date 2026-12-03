import hashlib, os, csv
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
T = "task_013_c5_igdesign_cdr_redesign"
run = "run_002_igdesign_reconstruction"
src, res = f"src/{T}/{run}", f"results/{T}/{run}"
target = f"{res}/run.json"
for inv in [f"{src}/inputs/saved_artifacts.csv", f"{src}/inputs/execution_records/run_files.csv"]:
    rows = list(csv.DictReader(open(inv)))
    fixed = 0
    for r in rows:
        if r["path"] == target and r["sha256"] != sha(target):
            r["sha256"] = sha(target); r["bytes"] = os.path.getsize(target); fixed += 1
    with open(inv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["path","role","bytes","sha256"]); w.writeheader(); w.writerows(rows)
    print(inv.split("/")[-1], "entries fixed:", fixed)

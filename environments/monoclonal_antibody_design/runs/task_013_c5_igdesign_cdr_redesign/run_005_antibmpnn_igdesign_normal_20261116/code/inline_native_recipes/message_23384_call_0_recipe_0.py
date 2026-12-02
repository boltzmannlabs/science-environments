import hashlib, os, csv
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
T = "task_013_c5_igdesign_cdr_redesign"
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    src, res = f"src/{T}/{run}", f"results/{T}/{run}"
    for inv in [f"{src}/inputs/saved_artifacts.csv", f"{src}/inputs/execution_records/run_files.csv"]:
        rows = list(csv.DictReader(open(inv)))
        for r in rows:
            r["sha256"] = sha(r["path"]); r["bytes"] = os.path.getsize(r["path"])
        with open(inv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["path","role","bytes","sha256"]); w.writeheader(); w.writerows(rows)
    y = open(f"{src}/run.yaml").read()
    # refresh run.json hash line only (config + snapshot hashes unchanged)
    import re
    rj = sha(f"{res}/run.json")
    y = re.sub(r"(config:\n  path: \.\./\.\./\.\./results/" + T + f"/{run}/run\.json\n  sha256: )[0-9a-f]+", r"\1"+rj, y)
    open(f"{src}/run.yaml","w").write(y)
    assert rj in open(f"{src}/run.yaml").read()
    print(run, "inventories + run.yaml run.json hash refreshed;", rj[:16])

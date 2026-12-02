import json, hashlib, os, csv
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    src, res = f"src/$T/{run}", f"results/$T/{run}"
    # refresh changed inventory entries: run.json + configs json
    for inv in [f"{src}/inputs/saved_artifacts.csv", f"{src}/inputs/execution_records/run_files.csv"]:
        rows = list(csv.DictReader(open(inv)))
        for r in rows:
            if r["path"].endswith("run.json") and r["path"].startswith("results/"):
                r["sha256"] = sha(r["path"]); r["bytes"] = os.path.getsize(r["path"])
            if r["path"] == f"configs/$T/{run}.json":
                r["sha256"] = sha(r["path"]); r["bytes"] = os.path.getsize(r["path"])
        with open(inv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["path","role","bytes","sha256"]); w.writeheader(); w.writerows(rows)
    # re-validate with correct resolver: @src/X -> paths.src/X
    rj = json.load(open(f"{res}/run.json"))
    assert rj["paths"]["src"] == src and rj["paths"]["results"] == res
    links = []
    def collect(v):
        if isinstance(v, str) and v.startswith("@"): links.append(v)
        elif isinstance(v, dict):
            for x in v.values(): collect(x)
        elif isinstance(v, list):
            for x in v: collect(x)
    collect(rj)
    bad = []
    for lnk in links:
        if lnk.startswith("@src/"): p = f"{src}/{lnk[5:]}"
        elif lnk.startswith("@results/"): p = f"{res}/{lnk[9:]}"
        else: bad.append(("unknown-root", lnk)); continue
        if not os.path.isfile(p): bad.append(("missing", lnk))
    # inventories fully re-verify
    inv_errs = []
    for inv in [f"{src}/inputs/saved_artifacts.csv", f"{src}/inputs/execution_records/run_files.csv"]:
        for r in csv.DictReader(open(inv)):
            if not os.path.isfile(r["path"]) or sha(r["path"]) != r["sha256"]:
                inv_errs.append(r["path"])
    # run.yaml hashes current
    y = open(f"{src}/run.yaml").read()
    ok_y = all(h in y for h in [sha(f"{res}/run.json"), sha(f"configs/$T/{run}.json"), sha(f"{src}/inputs/execution_records/full_config.json")])
    status = "PASS" if not bad and not inv_errs and ok_y else f"FAIL links={bad} inv={inv_errs} yaml={ok_y}"
    print(f"{run}: links={len(links)} inventory-refreshed -> {status}")
    for b in bad: print("   ", b)

import json, hashlib, os, csv, re
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
errs = []
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    src, res = f"src/$T/{run}", f"results/$T/{run}"
    # 1. 5-key config exact
    cfg = json.load(open(f"configs/$T/{run}.json"))
    assert set(cfg) == {"use_subagent","llm_model","llm_version","tokens_used","time_budget"}, run
    assert cfg["use_subagent"] is False and cfg["llm_model"]=="glm" and cfg["llm_version"]=="5.3"
    # 2. full_config.json unchanged 8-key snapshot
    fc = json.load(open(f"{src}/inputs/execution_records/full_config.json"))
    assert set(fc) == {"task_id","run_id","workflow_id","objective","inputs","parameters","outputs","evaluation"}
    assert fc["run_id"] == run
    # 3. run.json paths root-relative once; no self-reference, no @configs
    rj = json.load(open(f"{res}/run.json"))
    assert rj["paths"] == {"src": src, "results": res}, (run, rj["paths"])
    # 4. every @ link resolves under src/ or results/ roots
    links = []
    def collect(v, key=None):
        if isinstance(v, str) and v.startswith("@"): links.append((key, v))
        elif isinstance(v, dict):
            for k, x in v.items(): collect(x, k)
        elif isinstance(v, list):
            for x in v: collect(x, key)
    collect(rj)
    for key, lnk in links:
        p = lnk[1:]  # strip @
        if not (os.path.exists(p) or os.path.isfile(p)):
            errs.append(f"{run}: unresolvable {key} -> {lnk}")
    # 5. evidence hash chain
    assert rj["evidence"]["original_config"] == "@src/inputs/execution_records/full_config.json"
    assert rj["evidence"]["original_config_sha256"] == sha(f"{src}/inputs/execution_records/full_config.json")
    # 6. run.yaml chains
    y = open(f"{src}/run.yaml").read()
    for h, label in [(sha(f"{res}/run.json"),"run.json"), (sha(f"configs/$T/{run}.json"),"config"), (sha(f"{src}/inputs/execution_records/full_config.json"),"snapshot")]:
        assert h in y, f"{run}: run.yaml missing {label} hash"
    # 7. inventories still hash-verify (files unchanged since)
    for inv in [f"{src}/inputs/saved_artifacts.csv", f"{src}/inputs/execution_records/run_files.csv"]:
        for r in csv.DictReader(open(inv)):
            if r["path"] == f"configs/$T/{run}.json":
                if sha(r["path"]) != r["sha256"]:
                    errs.append(f"{run}: inventory stale for configs json")
            elif not os.path.isfile(r["path"]) or sha(r["path"]) != r["sha256"]:
                errs.append(f"{run}: inventory mismatch {r['path']}")
    print(f"{run}: links checked={len(links)}")
print("ERRORS:" if errs else "ALL CONTRACT CHECKS PASS")
for e in errs: print(" -", e)

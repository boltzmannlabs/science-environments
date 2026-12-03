import json, hashlib
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    p = f"results/$T/{run}/run.json"
    d = json.load(open(p))
    # paths: root-relative, declared once, no self-reference
    d["paths"] = {"src": f"src/$T/{run}", "results": f"results/$T/{run}"}
    # evidence.original_config -> full_config.json snapshot with its actual sha
    fc = f"src/$T/{run}/inputs/execution_records/full_config.json"
    d["evidence"]["original_config"] = "@src/inputs/execution_records/full_config.json"
    d["evidence"]["original_config_sha256"] = sha(fc)
    # normalize ALL run-scoped links to @src/... or @results/... (strip task/run prefix, @configs alias)
    def fix(v):
        if isinstance(v, str):
            if v.startswith("@configs/"):
                return "@src/inputs/execution_records/full_config.json"
            for pref in (f"@results/$T/{run}/", f"@src/$T/{run}/"):
                if v.startswith(pref):
                    return ("@results/" if "results" in pref else "@src/") + v[len(pref):]
            return v
        if isinstance(v, list): return [fix(x) for x in v]
        if isinstance(v, dict): return {k: fix(x) for k, x in v.items()}
        return v
    d = fix(d)
    json.dump(d, open(p, "w"), indent=1)
    print(run, "run.json repaired; fc sha:", sha(fc)[:16])

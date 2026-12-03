import json, hashlib, os, csv
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
errs = []
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    src, res = f"src/$T/{run}", f"results/$T/{run}"
    rj = json.load(open(f"{res}/run.json"))
    assert rj["paths"] == {"src": src, "results": res}
    # collect links; allow annotated strings (path part before " (")
    links = []
    def collect(v):
        if isinstance(v, str) and v.startswith("@"): links.append(v)
        elif isinstance(v, dict):
            for x in v.values(): collect(x)
        elif isinstance(v, list):
            for x in v: collect(x)
    collect(rj)
    for lnk in links:
        pathpart = lnk.split(" (")[0]
        if pathpart.startswith("@src/"): p = f"{src}/{pathpart[5:]}"
        elif pathpart.startswith("@results/"): p = f"{res}/{pathpart[9:]}"
        else: errs.append(f"{run}: unknown root {lnk}"); continue
        if not os.path.isfile(p): errs.append(f"{run}: missing {lnk}")
    # evidence chain
    fc = f"{src}/inputs/execution_records/full_config.json"
    assert rj["evidence"]["original_config"] == "@src/inputs/execution_records/full_config.json"
    assert rj["evidence"]["original_config_sha256"] == sha(fc)
    # full_config unchanged + 8 keys
    fcd = json.load(open(fc))
    assert set(fcd) == {"task_id","run_id","workflow_id","objective","inputs","parameters","outputs","evaluation"}
    # 5-key config
    cfg = json.load(open(f"configs/$T/{run}.json"))
    assert set(cfg) == {"use_subagent","llm_model","llm_version","tokens_used","time_budget"}
    # refresh inventories LAST (run.json/config changed this pass)
    for inv in [f"{src}/inputs/saved_artifacts.csv", f"{src}/inputs/execution_records/run_files.csv"]:
        rows = list(csv.DictReader(open(inv)))
        for r in rows:
            r["sha256"] = sha(r["path"]); r["bytes"] = os.path.getsize(r["path"])
        with open(inv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["path","role","bytes","sha256"]); w.writeheader(); w.writerows(rows)
    # run.yaml refresh LAST
    y = f"""run_id: {run}
task_id: $T
workflow_id: {'wf_antibmpnn_fixed_backbone_cdr_redesign' if '001' in run else 'wf_igdesign_reference_backbone_reconstruction'}
status: completed
lineage:
  parent: null
  derived_from: released Eculizumab-C5 benchmark (IgDesign preprint 2023; AbSciBio/igdesign @70431ee)
  historical_components:
  - {'ig_hcdr3_s031 original Boltz2 request excluded (transcription deviation; corrected doc 6afb4636c3dde753301b1c12)' if '001' in run else 'attempt1 conda-shell crash (no scientific effect); attempt2 SEQRES off-by-one (fixed)'}
config:
  path: ../../../results/$T/{run}/run.json
  sha256: {sha(f'{res}/run.json')}
last_update: '2026-11-16T18:55:00+00:00'
artifact_manifest: inputs/saved_artifacts.csv
config_json: ../../../configs/$T/{run}.json
config_sha256: {sha(f'configs/$T/{run}.json')}
scientific_config_snapshot: inputs/execution_records/full_config.json
scientific_config_snapshot_sha256: {sha(fc)}
"""
    open(f"{src}/run.yaml","w").write(y)
    print(f"{run}: links={len(links)} all resolve; inventories+run.yaml refreshed final")
print("FINAL:", "ALL PASS" if not errs else errs)
# post-refresh re-verify inventories + yaml in one sweep
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    src, res = f"src/$T/{run}", f"results/$T/{run}"
    for inv in [f"{src}/inputs/saved_artifacts.csv", f"{src}/inputs/execution_records/run_files.csv"]:
        for r in csv.DictReader(open(inv)):
            assert sha(r["path"]) == r["sha256"], (inv, r["path"])
    y = open(f"{src}/run.yaml").read()
    for p_, lbl in [(f"{res}/run.json","rj"), (f"configs/$T/{run}.json","cfg"), (f"{src}/inputs/execution_records/full_config.json","fc")]:
        assert sha(p_) in y, (run, lbl)
print("POST-REFRESH SWEEP: inventories hash-verify; run.yaml chains current")

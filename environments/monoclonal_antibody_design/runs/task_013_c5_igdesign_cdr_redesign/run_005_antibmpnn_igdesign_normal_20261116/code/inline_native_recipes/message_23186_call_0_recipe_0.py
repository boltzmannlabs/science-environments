import json, hashlib, os, csv
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    fcsha = sha(f"src/$T/{run}/inputs/execution_records/full_config.json")
    cfgsha = sha(f"configs/$T/{run}.json")
    rjsha = sha(f"results/$T/{run}/run.json")
    y = f"""run_id: {run}
task_id: $T
workflow_id: {"wf_antibmpnn_fixed_backbone_cdr_redesign" if "001" in run else "wf_igdesign_reference_backbone_reconstruction"}
status: completed
lineage:
  parent: null
  derived_from: released Eculizumab-C5 benchmark (IgDesign preprint 2023; AbSciBio/igdesign @70431ee)
  historical_components:
  - {'ig_hcdr3_s031 original Boltz2 request excluded (transcription deviation; corrected doc 6afb4636c3dde753301b1c12)' if '001' in run else 'attempt1 conda-shell crash (no scientific effect); attempt2 SEQRES off-by-one (fixed)'}
config:
  path: ../../../results/$T/{run}/run.json
  sha256: {rjsha}
last_update: '2026-11-16T18:50:00+00:00'
artifact_manifest: inputs/saved_artifacts.csv
config_json: ../../../configs/$T/{run}.json
config_sha256: {cfgsha}
scientific_config_snapshot: inputs/execution_records/full_config.json
scientific_config_snapshot_sha256: {fcsha}
"""
    open(f"src/$T/{run}/run.yaml","w").write(y)
    # usage basis into observable events (config record)
    basis = ("config tokens/time are ~estimates: chat-attributed GLM usage for this run's window; "
             "tokens input_output + cache_reads recorded separately; not a per-token metered total")
    with open(f"src/$T/{run}/inputs/execution_records/observable_events.jsonl","a") as f:
        f.write(json.dumps({"utc":"2026-11-16T18:50Z","event":"configs/<task>/<run>.json replaced with 5-key Agent-Scientist settings record; "+basis})+"\n")
    print(run, "run.yaml refreshed; rj", rjsha[:16], "cfg", cfgsha[:16], "fc", fcsha[:16])

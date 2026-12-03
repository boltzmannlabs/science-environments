import hashlib
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
T = "task_013_c5_igdesign_cdr_redesign"
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    src, res = f"src/{T}/{run}", f"results/{T}/{run}"
    y = f"""run_id: {run}
task_id: {T}
workflow_id: {'wf_antibmpnn_fixed_backbone_cdr_redesign' if '001' in run else 'wf_igdesign_reference_backbone_reconstruction'}
status: completed
lineage:
  parent: null
  derived_from: released Eculizumab-C5 benchmark (IgDesign preprint 2023; AbSciBio/igdesign @70431ee)
  historical_components:
  - {'ig_hcdr3_s031 original Boltz2 request excluded (transcription deviation; corrected doc 6afb4636c3dde753301b1c12)' if '001' in run else 'attempt1 conda-shell crash (no scientific effect); attempt2 SEQRES off-by-one (fixed)'}
config:
  path: ../../../results/{T}/{run}/run.json
  sha256: {sha(f'{res}/run.json')}
last_update: '2026-11-16T19:02:00+00:00'
artifact_manifest: inputs/saved_artifacts.csv
config_json: ../../../configs/{T}/{run}.json
config_sha256: {sha(f'configs/{T}/{run}.json')}
scientific_config_snapshot: inputs/execution_records/full_config.json
scientific_config_snapshot_sha256: {sha(f'{src}/inputs/execution_records/full_config.json')}
"""
    open(f"{src}/run.yaml","w").write(y)
    c = open(f"{src}/run.yaml").read()
    assert sha(f"{res}/run.json") in c and sha(f"configs/{T}/{run}.json") in c and sha(f"{src}/inputs/execution_records/full_config.json") in c
    print(run, "run.yaml rewritten; rj", sha(f"{res}/run.json")[:16])

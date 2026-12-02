import json, hashlib, os, csv
A = os.getcwd(); T = "$T"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
def inv(prefix, paths):
    rows = []
    for p in paths:
        fp = os.path.join(A, p)
        if os.path.isfile(fp):
            rows.append({"path": p, "role": "results", "bytes": os.path.getsize(fp), "sha256": sha(fp)})
    return rows
r1_files = [
 f"results/{T}/run_001_antibmpnn_matched/report.md",
 f"results/{T}/run_001_antibmpnn_matched/run.json",
 f"results/{T}/run_001_antibmpnn_matched/benchmark_comparison.csv",
 f"results/{T}/run_001_antibmpnn_matched/candidates.csv",
 f"results/{T}/run_001_antibmpnn_matched/shortlist.csv",
 f"results/{T}/run_001_antibmpnn_matched/metrics_summary.json",
 f"results/{T}/run_001_antibmpnn_matched/sequences.fasta",
 f"results/{T}/run_001_antibmpnn_matched/raw/scrmsd_analysis.json",
 f"results/{T}/run_001_antibmpnn_matched/raw/native_vs_crystal.json",
 f"results/{T}/run_001_antibmpnn_matched/raw/constraint_verification.json",
 f"results/{T}/run_001_antibmpnn_matched/raw/antibmpnn_hcdr3only_results.csv",
 f"results/{T}/run_001_antibmpnn_matched/raw/antibmpnn_hcdr123_results.csv",
 f"results/{T}/run_001_antibmpnn_matched/raw/antibmpnn_hcdr3only_metrics.csv",
 f"results/{T}/run_001_antibmpnn_matched/raw/antibmpnn_hcdr123_metrics.csv",
 f"results/{T}/selected_candidates.json",
 f"results/{T}/aar_evaluation.json",
] + [f"results/{T}/run_001_antibmpnn_matched/raw/boltz2/{f}" for f in sorted(os.listdir(f"results/{T}/run_001_antibmpnn_matched/raw/boltz2"))] \
  + [f"results/{T}/run_001_antibmpnn_matched/structures/esmfold/{f}" for f in sorted(os.listdir(f"results/{T}/run_001_antibmpnn_matched/structures/esmfold"))]
r2_files = [
 f"results/{T}/run_002_igdesign_reconstruction/report.md",
 f"results/{T}/run_002_igdesign_reconstruction/run.json",
 f"results/{T}/run_002_igdesign_reconstruction/aar_table.csv",
 f"results/{T}/run_002_igdesign_reconstruction/aar_evaluation.json",
] + [f"results/{T}/run_002_igdesign_reconstruction/raw/{f}" for f in sorted(os.listdir(f"results/{T}/run_002_igdesign_reconstruction/raw"))]
for run, files in [("run_001_antibmpnn_matched", r1_files), ("run_002_igdesign_reconstruction", r2_files)]:
    rows = inv(A, files)
    for dest in [f"src/{T}/{run}/inputs/saved_artifacts.csv", f"src/{T}/{run}/inputs/execution_records/run_files.csv"]:
        with open(dest, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["path","role","bytes","sha256"]); w.writeheader(); w.writerows(rows)
    print(run, "inventory:", len(rows), "files")
# run.yaml files
cfg1sha = sha(f"configs/{T}/run_001_antibmpnn_matched.json"); cfg2sha = sha(f"configs/{T}/run_002_igdesign_reconstruction.json")
rj1sha = sha(f"results/{T}/run_001_antibmpnn_matched/run.json"); rj2sha = sha(f"results/{T}/run_002_igdesign_reconstruction/run.json")
y1 = f"""run_id: run_001_antibmpnn_matched
task_id: {T}
workflow_id: wf_antibmpnn_fixed_backbone_cdr_redesign
status: completed
lineage:
  parent: null
  derived_from: released Eculizumab-C5 benchmark (IgDesign preprint 2023; AbSciBio/igdesign @70431ee)
  historical_components:
  - ig_hcdr3_s031 original Boltz2 request (doc 6afb3cd1ef7b50fcff15bed4) excluded as
    input-transcription deviation; corrected programmatically (doc 6afb4636c3dde753301b1c12)
counts:
  candidates_generated: 200
  candidates_selected: 6
  structures_evaluated: 14
  excluded_deviations: 1
config:
  path: ../../../results/{T}/run_001_antibmpnn_matched/run.json
  sha256: {rj1sha}
last_update: '2026-11-16T18:40:00+00:00'
artifact_manifest: inputs/saved_artifacts.csv
config_json: ../../../configs/{T}/run_001_antibmpnn_matched.json
config_sha256: {cfg1sha}
"""
y2 = f"""run_id: run_002_igdesign_reconstruction
task_id: {T}
workflow_id: wf_igdesign_reference_backbone_reconstruction
status: completed
lineage:
  parent: null
  derived_from: released Eculizumab-C5 benchmark (IgDesign preprint 2023; AbSciBio/igdesign @70431ee)
  historical_components:
  - attempt1 conda-shell launch crash (environment noise, no scientific effect)
  - attempt2 SEQRES chain-column off-by-one (fixed before successful attempt3)
counts:
  samples_generated: 202
  configs: 4
config:
  path: ../../../results/{T}/run_002_igdesign_reconstruction/run.json
  sha256: {rj2sha}
last_update: '2026-11-16T18:40:00+00:00'
artifact_manifest: inputs/saved_artifacts.csv
config_json: ../../../configs/{T}/run_002_igdesign_reconstruction.json
config_sha256: {cfg2sha}
"""
open(f"src/{T}/run_001_antibmpnn_matched/run.yaml","w").write(y1)
open(f"src/{T}/run_002_igdesign_reconstruction/run.yaml","w").write(y2)
print("run.yaml files written")

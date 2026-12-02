import json, hashlib
run = {
  "schema_version": "1.0",
  "task_id": "$T",
  "run_id": "run_002_igdesign_reconstruction",
  "workflow_id": "wf_igdesign_reference_backbone_reconstruction",
  "status": "completed",
  "paths": {"src": "@src/$T/run_002_igdesign_reconstruction", "results": "@results/$T/run_002_igdesign_reconstruction"},
  "preparation": {
    "objective": "IgDesign reference-backbone masked native reconstruction (HCDR3-only + HCDR123; 1-shot + 100-pool) reproducing the released Eculizumab-C5 AAR benchmark",
    "inputs": {"reference_pdb": "inputs/5i5k_HLB.pdb (5I5K Fv, fixed)", "masks": "inputs/masks.json", "ag_crop": "inputs/ag_crop.json", "benchmark_csv": "@src/$T/run_001_antibmpnn_matched/inputs/Eculizumab-C5.csv"},
    "inventory": "4 sampling configs; 202 samples total; native kept in evaluator only"},
  "stages": [
    {"purpose": "backbone_and_mask_preparation", "state": "completed", "depends_on": []},
    {"purpose": "igdesign_sampling_4_configs", "state": "completed", "depends_on": ["backbone_and_mask_preparation"]},
    {"purpose": "output_verification", "state": "completed", "depends_on": ["igdesign_sampling_4_configs"]},
    {"purpose": "aar_evaluation_vs_released_benchmark", "state": "completed", "depends_on": ["output_verification"]}],
  "tools": [
    {"tool": "IgDesign", "source": "open source (local ckpt, RTX 3090, GPU flock)", "inputs": "fixed 5I5K Fv backbone, CDR masks, budgets 1/100 per scope", "outputs": "raw/hcdr3_{1shot,100}.csv, raw/hcdr123_{1shot,100}.csv (+config.pkl)"},
    {"tool": "evaluate_aar.py", "source": "in-repo code", "inputs": "generated CSVs + native CDRs + released benchmark rows", "outputs": "aar_table.csv, aar_evaluation.json"}],
  "outcome": {
    "counts": {"samples_generated": 202, "configs": 4, "full_native_cdr_recoveries": 0},
    "conclusions": "Consistent single-case reproduction of the released AAR benchmark (pool HCDR3 mean 0.519 vs released 0.483; HCDR1/2 within 0.02-0.03).",
    "key_values": {"hcdr3_pool_hcdr3_mean_aar": 0.519, "hcdr3_pool_hcdr3_max_aar": 0.667, "hcdr123_pool_hcdr1_mean": 0.645, "hcdr123_pool_hcdr2_mean": 0.725}},
  "evidence": {
    "tool_details": "@src/$T/run_002_igdesign_reconstruction/inputs/execution_records/tool_details.json",
    "activity_log": "@src/$T/run_002_igdesign_reconstruction/logs/agent_scientist_log.md",
    "execution_summary": "@src/$T/run_002_igdesign_reconstruction/logs/execution_summary.md",
    "original_config": "@configs/$T/run_002_igdesign_reconstruction.json",
    "original_config_sha256": hashlib.sha256(open("configs/$T/run_002_igdesign_reconstruction.json","rb").read()).hexdigest()},
  "artifact_links": {
    "workflow_md": "@src/$T/run_002_igdesign_reconstruction/workflow.md",
    "report_md": "report.md",
    "aar_table_csv": "aar_table.csv",
    "aar_evaluation_json": "aar_evaluation.json",
    "raw": "raw",
    "run_json": "run.json"},
  "lineage": {"parent": None, "derived_from": "released Eculizumab-C5 benchmark (IgDesign preprint 2023; AbSciBio/igdesign @70431ee)", "historical_components": ["attempt1 conda-shell launch crash (no scientific effect)", "attempt2 SEQRES column off-by-one (fixed)"]}
}
json.dump(run, open("$R2/run.json","w"), indent=1)
print("run_002 run.json written; config sha:", run["evidence"]["original_config_sha256"][:16])

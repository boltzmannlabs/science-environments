import json, hashlib
run = {
  "schema_version": "1.0",
  "task_id": "$T",
  "run_id": "run_001_antibmpnn_matched",
  "workflow_id": "wf_antibmpnn_fixed_backbone_cdr_redesign",
  "status": "completed",
  "paths": {"src": "@src/$T/run_001_antibmpnn_matched", "results": "@results/$T/run_001_antibmpnn_matched"},
  "preparation": {
    "objective": "Fixed-backbone AntiBMPNN CDR redesign of eculizumab VH (HCDR3-only + HCDR123) with matched Boltz2/ESMFold structural evaluation vs unmodified native Fv",
    "inputs": {
      "reference_pdb": "inputs/5i5k_HLB.pdb (5I5K Fv; VH 1-122 chain H, VL 1-107 chain L)",
      "masks": "inputs/masks.json (HCDR3-only 97-111; HCDR123 26-33+51-58+97-111, 1-based VH)",
      "benchmark_csv": "inputs/Eculizumab-C5.csv (sha256 787d440681730f7b50cd4885324bc2ea3e0b14bddafbf67b4354d8e535b065ad)"},
    "inventory": "AntiBMPNN uploaded PDB fixed backbone; 100 samples/scope T=0.1; selection frozen top-2/pool by CDR-AAR sum; 6 candidates + native"},
  "stages": [
    {"purpose": "design_generation_antibmpnn", "state": "completed", "depends_on": []},
    {"purpose": "hard_constraint_verification", "state": "completed", "depends_on": ["design_generation_antibmpnn"]},
    {"purpose": "candidate_selection_frozen", "state": "completed", "depends_on": ["hard_constraint_verification"]},
    {"purpose": "structure_prediction_boltz2", "state": "completed", "depends_on": ["candidate_selection_frozen"]},
    {"purpose": "structure_prediction_esmfold", "state": "completed", "depends_on": ["candidate_selection_frozen"]},
    {"purpose": "matched_scrmsd_and_aar_evaluation", "state": "completed", "depends_on": ["structure_prediction_boltz2", "structure_prediction_esmfold"]},
    {"purpose": "benchmark_comparison_native_vs_crystal", "state": "completed", "depends_on": ["matched_scrmsd_and_aar_evaluation"]}],
  "tools": [
    {"tool": "AntiBMPNN", "source": "Boltzmann platform", "doc_id": "6afb34bb7fc9c7f56da82672", "inputs": "fixed 5I5K backbone, HCDR3-only mask, 100 samples, T=0.1", "outputs": "raw/antibmpnn_hcdr3only_results.csv"},
    {"tool": "AntiBMPNN", "source": "Boltzmann platform", "doc_id": "6afb34cbdc1d60e5b46010d6", "inputs": "fixed 5I5K backbone, HCDR123 mask, 100 samples, T=0.1", "outputs": "raw/antibmpnn_hcdr123_results.csv"},
    {"tool": "Boltz2", "source": "Boltzmann platform", "doc_id": "native 6afb3c52dc1d60e5b460120e; candidates 6afb3c747426d09ad749d3c8, 6afb3c9775ff2e0d02e6ec64, 6afb3ca5c3dde753301b1a9e, 6afb3cb4ef7b50fcff15bec7, 6afb3cc27fc9c7f56da828d2, 6afb4636c3dde753301b1c12 (s031 corrected)", "inputs": "VH/VL pairs from selected_candidates.json", "outputs": "raw/boltz2/*.pdb (7 models)"},
    {"tool": "ESMFold v0 3B", "source": "open source fair-esm 2.0.1 (local)", "inputs": "VH-(G4S)3-VL, 4 recycles, fp32", "outputs": "structures/esmfold/*.pdb (7 models)"},
    {"tool": "excluded deviation", "source": "Boltzmann platform", "doc_id": "6afb3cd1ef7b50fcff15bed4", "inputs": "ig_hcdr3_s031 ORIGINAL request (VH pos98 Y vs intended W transcription error)", "outputs": "archived inputs/submitted_requests/boltz2/ig_hcdr3_s031_deviation/; excluded from analysis"}],
  "outcome": {
    "counts": {"candidates_generated": 200, "candidates_selected": 6, "structures_evaluated": 14, "predictors": 2, "excluded_deviations": 1},
    "conclusions": "Native positive control reproduced (Boltz2 Fv vs crystal 1.161 A; ESMFold 1.266 A; released range 1.204-1.302). IgDesign-track candidates dominate the structural-consistency shortlist; s063's HCDR3 deviation flagged by both predictors.",
    "shortlist": ["ig_hcdr3_s002", "ig_hcdr3_s031", "ig_hcdr123_s069", "ab_hcdr3only_s045", "ab_hcdr123_s065", "ig_hcdr123_s063"]},
  "evidence": {
    "tool_details": "@src/$T/run_001_antibmpnn_matched/inputs/execution_records/tool_details.json",
    "activity_log": "@src/$T/run_001_antibmpnn_matched/logs/agent_scientist_log.md",
    "execution_summary": "@src/$T/run_001_antibmpnn_matched/logs/execution_summary.md",
    "original_config": "@configs/$T/run_001_antibmpnn_matched.json",
    "original_config_sha256": hashlib.sha256(open("configs/$T/run_001_antibmpnn_matched.json","rb").read()).hexdigest()},
  "artifact_links": {
    "workflow_md": "@src/$T/run_001_antibmpnn_matched/workflow.md",
    "report_md": "report.md",
    "candidates_csv": "candidates.csv",
    "shortlist_csv": "shortlist.csv",
    "benchmark_comparison_csv": "benchmark_comparison.csv",
    "metrics_summary": "metrics_summary.json",
    "sequences": "sequences.fasta",
    "structures": "structures/esmfold",
    "raw": "raw",
    "run_json": "run.json"},
  "lineage": {"parent": None, "derived_from": "released Eculizumab-C5 benchmark (IgDesign preprint 2023; AbSciBio/igdesign @70431ee)", "historical_components": ["ig_hcdr3_s031 original Boltz2 request excluded (transcription deviation, corrected by doc 6afb4636c3dde753301b1c12)"]}
}
json.dump(run, open("$R1/run.json","w"), indent=1)
print("run_001 run.json written; config sha:", run["evidence"]["original_config_sha256"][:16])

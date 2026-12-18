# Results

Result packages follow `results/<task-id>/<run-id>/` with `REPORT.md`, `provenance.json`, summary tables, and normalized generated outputs under `raw/` or `artifacts/`.

Currently retained:
- [`TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/`](TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/) — baLAC multicopper laccase (`REPORT.md`, 22 normalized artifacts, [`evaluation.json`](TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/evaluation.json): `completed`, outcome Rejected).
- [`TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/`](TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/) — PE-relevant laccase × CBM1 fusion optimization (`REPORT.md`, `task002_all_results.csv`, `final_candidates.fasta`, `fusion_ranking.json`, `provenance.json`). Files move with the restructure: all results live inside `results/TASK-002/<run-id>/`.
- [`TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/`](TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/) — Co-type nitrile hydratase thermostability (`report.md`, `metrics.json`, `shortlist.csv`, `variant_manifest.csv`, `raw/`, `structures/`). All result files live inside the run directory.
- [`TASK-004/run_001_ca_zn_ddg_20261208_1330/`](TASK-004/run_001_ca_zn_ddg_20261208_1330/) — Zinc carbonic anhydrase stability (`report.md`, `metrics.json`, `shortlist.csv`, `doubles_rank.csv`, `variant_manifest.csv`, `parent_scan_full.csv`, `ddg_screen_results.json`, `benchmark_comparison.csv`, `structures/`, `raw/`). All result files live inside the run directory.
- [`TASK-005/run_001_tyrosinase_ddg_20261208/`](TASK-005/run_001_tyrosinase_ddg_20261208/) — MelC2 thermostability screen (`report.md`, `metrics.json`, `parent_inputs.json`, `evaluation.json`, `shortlist.csv`, `variant_manifest.csv`, `designed_sequences.fasta`, `benchmark_comparison.csv`, `raw/`, `structures/`).

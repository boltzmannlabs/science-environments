# Results

Result packages follow `results/<task-id>/<run-id>/` with `REPORT.md`, `provenance.json`, `evaluation.json`, summary tables, and normalized generated outputs under `artifacts/`.

Currently retained:
- [`TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/`](TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/) — baLAC multicopper laccase (`REPORT.md`, `provenance.json`, `evaluation.json`, 22 normalized artifacts under `artifacts/`).
- [`TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/`](TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/) — PE-relevant laccase × CBM1 fusion optimization (`REPORT.md`, `provenance.json`, `evaluation.json`, 87 normalized artifacts under `artifacts/`).
- [`TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/`](TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/) — Co-type nitrile hydratase thermostability (`REPORT.md`, `provenance.json`, `evaluation.json`, `metrics.json`, `shortlist.csv`, `variant_manifest.csv`, 59 normalized artifacts under `artifacts/`).
- [`TASK-004/run_001_ca_zn_ddg_20261208_1330/`](TASK-004/run_001_ca_zn_ddg_20261208_1330/) — Zinc carbonic anhydrase stability (`REPORT.md`, `provenance.json`, `evaluation.json`, `metrics.json`, `shortlist.csv`, `doubles_rank.csv`, `variant_manifest.csv`, 922 normalized artifacts under `artifacts/`).
- [`TASK-005/run_001_tyrosinase_ddg_20261208/`](TASK-005/run_001_tyrosinase_ddg_20261208/) — MelC2 thermostability screen (`REPORT.md`, `provenance.json`, `evaluation.json`, `metrics.json`, `shortlist.csv`, `variant_manifest.csv`, 17 normalized artifacts under `artifacts/`).

Each `provenance.json` records `run_reference` per artifact and `run_reference_map` mapping every `<run_reference>` filename token to its canonical `run_id`.

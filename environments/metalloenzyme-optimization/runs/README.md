# Runs

Execution records are organized as `runs/<task-id>/<run-id>/` containing canonical `run.json`, `resolved_config.json`, `input_manifest.json`, `workflow.md`, `inputs/{raw,processed}/`, `code/`, and `logs/`. Task-scoped notes:

- [`TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/`](TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/) — `metalloenz_1` (`previous_run_id`: `TASK-001_20261201T095010Z`; status `partial`, stopped at WT TNC copper-parameter gate).
- [`TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/`](TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/) — Boltzmann MCP structure predictions + enzyme prediction bundle (75/75 returned); results in `results/TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/`.
- [`TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/`](TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/) — Co-type nitrile hydratase thermostability screen + honest docking; results in `results/TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/`.
- [`TASK-004/run_001_ca_zn_ddg_20261208_1330/`](TASK-004/run_001_ca_zn_ddg_20261208_1330/) — ThermoMPNN_agent parent saturation scan + epistatic double-mutant scan; results in `results/TASK-004/run_001_ca_zn_ddg_20261208_1330/`.
- [`TASK-005/run_001_tyrosinase_ddg_20261208/`](TASK-005/run_001_tyrosinase_ddg_20261208/) — MelC2 ThermoMPNN saturation screen; results in `results/TASK-005/run_001_tyrosinase_ddg_20261208/`.

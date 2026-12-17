# Results

Result packages are organized as `results/<task-id>/<run-id>/` and use the same identifiers as their run records and task configurations under `config/tasks/<task-id>.json` (with run-specific resolved configurations under `runs/<task-id>/<run-id>/resolved_config.json`).

Each evaluated run package includes:

```text
results/
└── <task-id>/
    └── <run-id>/
        ├── REPORT.md
        ├── provenance.json
        ├── artifacts/
        └── evaluation.json
```

New generated scientific artifacts under `artifacts/` must follow the root repository artifact naming convention (`<artifact_id>_<tool_name>_<timestamp_utc>_<run_reference>_<model_identifier>_<parameters>.<extension>`). `evaluation.json` records the four-stage binary classification (`0` = Fail, `1` = Pass, or `null`) and regression score (`0–10` or `null`) without stage-level sub-scores. The retained Task 001 scientific files predate that convention and keep their recorded filenames as explicitly classified legacy artifacts.

Currently retained:

- [`TASK-001/RUN-HISTORICAL-001/`](TASK-001/RUN-HISTORICAL-001/) — historical RFdiffusion2 retroaldolase result package (`GLP1_p03_variable_s02`).
- [`TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/`](TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/) — cysteine hydrolase (`REPORT.md`, 13 artifacts, [`evaluation.json`](TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/evaluation.json): completed, outcome Rejected).
- [`TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/`](TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/) — serine hydrolases (`REPORT.md`, 6 artifacts, [`evaluation.json`](TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/evaluation.json): completed, outcome Rejected).
- [`TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/`](TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/) — Riff-Diff retroaldolases (`REPORT.md`, 13 artifacts, [`evaluation.json`](TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/evaluation.json): completed, outcome Rejected).
- [`TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/`](TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/) — Riff-Diff MBHases (`REPORT.md`, 4 artifacts, [`evaluation.json`](TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/evaluation.json): completed, outcome Rejected).
- [`TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/`](TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/) — Kemp eliminases (`REPORT.md`, 2 artifacts, [`evaluation.json`](TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/evaluation.json): completed, outcome Rejected).
- [`TASK-007/run_20261203T105711Z/`](TASK-007/run_20261203T105711Z/) — Kemp elimination reaction-surface assessment (`REPORT.md`, 1 retained artifact (KE07 PDB), [`evaluation.json`](TASK-007/run_20261203T105711Z/evaluation.json): in_progress, outcome Rejected).

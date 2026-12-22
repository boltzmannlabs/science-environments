# Status

**Maturity: In Progress.** Fixed execution, internal review, bounded repair, frozen-run records and evidence validation are implemented. Scientific adapters and target-specific chemistry qualification remain separate requirements. RL is specified but not implemented. No qualified enzyme or experimental activity is established by this package.

## Publication scope

Tracking: [issue #86](https://github.com/boltzmannlabs/science-environments/issues/86). Publish the latest execution-policy and scientific-contract changes together with the standard environment layout. The CLI is `scripts/run.py`, supporting code is in `src/`, schemas/examples are in `config/`, and validation entrypoints are in `scripts/`. The generic agent instruction is `src/TASK.md`.

`tasks/` contains [seventeen scientific task definitions](tasks/README.md). Configuration, task definitions, run records, results and benchmark materials follow the repository-wide separation of responsibilities. Tasks `TASK-001` through `TASK-017` are retained in the publication package with matching `task_id`/`run_id`/`config_sha256` bindings in `config/tasks/`, `runs/`, `results/`, and `benchmark/`:

- `TASK-001` / [`RUN-HISTORICAL-001`](results/TASK-001/RUN-HISTORICAL-001/REPORT.md) — historical RFdiffusion2 retroaldolase package (`GLP1_p03_variable_s02`).
- `TASK-002` / [`run_001_rfd2_mpnn_placer_20261203_093411_ddb46a`](results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/REPORT.md) — `Denovo_2` cysteine hydrolase (`partial`; [`evaluation.json`](results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/evaluation.json): Rejected).
- `TASK-003` / [`run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0`](results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/REPORT.md) — `denovo_3` serine hydrolase (`partial`; [`evaluation.json`](results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/evaluation.json): Rejected).
- `TASK-004` / [`run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337`](results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/REPORT.md) — `denovo_4` Riff-Diff retroaldolase (`partial`, all 9 controller stages accepted; [`evaluation.json`](results/TASK-004/run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337/evaluation.json): Rejected).
- `TASK-005` / [`run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31`](results/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/REPORT.md) — `denovo_5` Riff-Diff MBHase (`partial`, Array A & B scaffolds; [`evaluation.json`](results/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/evaluation.json): Rejected).
- `TASK-006` / [`run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7`](results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/REPORT.md) — `denovo_6` Kemp eliminases (`partial`, paused at 49 GPU-h ceiling in `npt100`; [`evaluation.json`](results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/evaluation.json): Rejected).
- `TASK-007` / [`run_20261203T105711Z`](results/TASK-007/run_20261203T105711Z/REPORT.md) — `task_007 continuation` Kemp elimination reaction-surface assessment (`partial`, sampling in progress; [`evaluation.json`](results/TASK-007/run_20261203T105711Z/evaluation.json): Rejected / `in_progress`; KE07 and KE10(V131N) fully sampled, KE15/KE16/aqueous_acetate in flight).
- `TASK-008` / [`run_001_ame_motif_scaffold`](results/TASK-008/run_001_ame_motif_scaffold/REPORT.md) — AME motif scaffolding (`partial`, native RFD3 apo-motif scaffolding; [`evaluation.json`](results/TASK-008/run_001_ame_motif_scaffold/evaluation.json)).
- `TASK-009` / [`run_20261221T120608Z`](results/TASK-009/run_20261221T120608Z/REPORT.md) — MotifBench-30 scaffolding (`partial`, `1BCF_des0` folded; [`evaluation.json`](results/TASK-009/run_20261221T120608Z/evaluation.json)).
- `TASK-010` / [`run_20261218T0637Z`](results/TASK-010/run_20261218T0637Z/REPORT.md) — ESM3 PETase scaffolding (`partial`, 4 accepted CIFs; [`evaluation.json`](results/TASK-010/run_20261218T0637Z/evaluation.json)).
- `TASK-011` / [`run_001`](results/TASK-011/run_001/REPORT.md) — PLACER ensemble preorganization (`partial`, 5AN7 apo/holo ensembles; [`evaluation.json`](results/TASK-011/run_001/evaluation.json)).
- `TASK-012` / [`run_20261218_enzycontrol`](results/TASK-012/run_20261218_enzycontrol/REPORT.md) — EnzyControl substrate backbone (`partial`, `Genzyme_Generation` submission; [`evaluation.json`](results/TASK-012/run_20261218_enzycontrol/evaluation.json)).
- `TASK-013` / [`run_001_nac_lef_md_20261218T065000Z`](results/TASK-013/run_001_nac_lef_md_20261218T065000Z/REPORT.md) — NAC/LEF MD screening (`partial`, blocked on `6NT`/Amber `sander`; [`evaluation.json`](results/TASK-013/run_001_nac_lef_md_20261218T065000Z/evaluation.json)).
- `TASK-014` / [`run_20261218T090000Z`](results/TASK-014/run_20261218T090000Z/REPORT.md) — EnerZyme SAM MTase barrier (`partial`, surrogate 6-pt B3LYP/def2-SVP scan; [`evaluation.json`](results/TASK-014/run_20261218T090000Z/evaluation.json)).
- `TASK-015` / [`run_001`](results/TASK-015/run_001/REPORT.md) — MAPLE Diels-Alderase TS (`partial`, stopped at `run_ts_search.py` import failure; [`evaluation.json`](results/TASK-015/run_001/evaluation.json)).
- `TASK-016` / [`run_20261218T000000Z`](results/TASK-016/run_20261218T000000Z/REPORT.md) — Zn metallohydrolase design (`partial`, 2 His/Thr-shell backbones; [`evaluation.json`](results/TASK-016/run_20261218T000000Z/evaluation.json)).
- `TASK-017` / [`run_20261218T071000Z`](results/TASK-017/run_20261218T071000Z/REPORT.md) — Cofactor-free luciferase design (`partial`, NTF2 monomer & sequence prep; [`evaluation.json`](results/TASK-017/run_20261218T071000Z/evaluation.json)).

## Preserved implementation and test history

The reviewed package and its full original regression suite are preserved in [pre-layout commit 7c81252](https://github.com/boltzmannlabs/science-environments/commit/7c81252d67857d1025103a1042d09f58e2671812). Earlier frozen runs must continue with their own runtime and accounting; reorganizing this package does not migrate or renew them. The latest implementation requires new run snapshots.

`scripts/check_regressions.py` reads that pinned commit from local Git history, adapts file-location assumptions and executes the existing tests in a temporary directory against the current package. It requires Python, jsonschema, PyYAML and NumPy. OpenMM-specific coverage is skipped when unavailable. Use a Git checkout containing the pinned commit; a source ZIP or depth-one clone may omit it. The script performs no network fetch or scientific-provider submission.

## Validation

Reorganization and provenance checks: **2264 specification checks passed** (`TASK-001`–`TASK-017` included). No scientific or live-agent jobs were submitted. These are software and contract checks, not enzyme qualification.

The `TASK-007` run record was assembled on 17 December 2026 from the approved reconstructed plan (SHA `5c767402...`, 148 frozen inputs verified) and the live controller (KE07/KE10(V131N) completed, KE15/KE16/aqueous_acetate partially sampled). No activation free energy has been computed. `evaluation.json` is honestly marked `in_progress` with outcome `Rejected` because sampling, surface reconstruction and independent review are not complete.

Reproduce current checks from this directory:

```bash
python3 -B scripts/validate_environment.py
python3 -B scripts/check_regressions.py
```

Both scripts accept an optional `--report` path outside the environment; they leave the reserved directories unchanged.

## Acceptance

- Schemas, examples, documentation links and the requested top-level entries resolve.
- `tasks/` contains one descriptive directory and standard `task.md` file per stable task ID.
- `config/` separates schemas from shared examples; `runs/` and `results/` use matching task and run identities.
- `benchmark/` contains definitions and reference data; run-specific benchmark comparisons are retained with the corresponding result.
- Initialization freezes executable and instruction dependencies; resume uses the frozen `scripts/run.py`.
- Evidence binding, independent assessment, invalidation, recovery and resource boundaries remain intact.
- Scientific qualification needs applicable controls and all mandatory chemistry, folding, assembly and property evidence. Software checks, confidence, docking and classical MD do not replace that evidence.

## Scientific tasks

The task catalogue covers RFdiffusion2 retroaldolase and cysteine-hydrolase design, serine hydrolases, Riff-Diff retroaldolases and MBHases, modern Kemp eliminases, and historical Kemp QM/MM calculations. Each task identifies its scientific objective, constraints, evaluation requirements and expected outputs. Experimental observations remain supporting context where applicable.

These task definitions establish no scientific result and do not configure scientific adapters or change execution permissions, budgets or qualification gates. The validator accepts Markdown task definitions while preserving the other reserved directories.

## Remaining requirements

Verify the actual harness, platform access, supported combined assembly/motif capabilities and target-specific reaction maps and calculation methods. The last platform audit did not confirm an appropriate aggregation executor or a complete catalytic-reaction executor; capabilities must be rechecked for each run. Missing evidence remains unresolved while independently eligible stages may proceed. Provider access restrictions require harness enforcement. Scientific/domain review remains pending; publication does not claim reviewer approval or successful end-to-end enzyme design.

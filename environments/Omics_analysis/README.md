# Omics Analysis

Ten independent omics-analysis tasks with historical computational outputs, benchmark references, and explicit execution provenance. This migration organizes existing evidence; it does not rerun an analysis or certify scientific accuracy.

## Start here

- [Current status and remaining work](STATUS.md)
- [Environment contract](ENVIRONMENT_SPEC.md)
- [Models, tools, versions and dependencies](MODELS_AND_TOOLS.md)
- [Migration policy and original-path mapping](MIGRATION.md)
- [Task catalogue](tasks/README.md)
- [Benchmark guide](benchmark/README.md)

## Structure

```text
Omics_analysis/
├── README.md, ENVIRONMENT_SPEC.md, STATUS.md, MODELS_AND_TOOLS.md, MIGRATION.md
├── tasks/
│   ├── README.md
│   └── <TASK-NNN-<slug>>/task.md
├── runs/<TASK-NNN-<slug>>/<run-id>/
│   ├── run.json
│   ├── input_manifest.json
│   ├── script_manifest.json
│   ├── input/                     # recovered input snapshots, where available
│   └── logs/                      # recovered execution logs, where available
├── results/<TASK-NNN-<slug>>/<run-id>/
│   ├── REPORT.md
│   ├── provenance.json
│   ├── artifacts/
│   └── evaluation/               # present for result packages with saved scores
│       ├── historical_metrics.json   # original saved benchmark score
│       └── evaluation.json           # manual four-stage evaluation
├── scripts/
│   ├── validate_structure.py     # read-only archive validator
│   └── analysis/<TASK-NNN-<slug>>/<run-id>/  # recovered analysis scripts by run
├── tests/                        # validator and scorer contract tests
├── benchmark/
│   ├── definitions/
│   ├── reference_data/
│   └── evaluation/               # benchmark scorers and evaluators
└── migration_map.json
```

Task folders use the complete `TASK-NNN-<slug>` name consistently under `tasks/`, `runs/`, `results/`, `scripts/analysis/`, and benchmark definitions/reference data. Metadata keeps the stable short ID (for example, `task_id: TASK-001`); paths use the full folder name.

Task slugs use lowercase kebab-case. Historical folder names were normalized through the mapping in `migration_map.json`; stable task IDs and scientific content were preserved.

This archive has no environment-local `config/`, `src/`, or `docs/decisions/` directory: there are no verified configuration snapshots, reusable source package or decision records to place there, so those directories are omitted. Available run config identifiers and hashes are retained as recorded metadata.

Benchmark evaluator code is under `benchmark/evaluation/`; `scripts/analysis/` holds recovered analysis code associated with task runs.

## Validate this archive

From the repository root:

```bash
python3 -B environments/Omics_analysis/scripts/validate_structure.py --json
python3 -B -m pytest environments/Omics_analysis/tests -q -p no:cacheprovider
```

Both commands need only the Python standard library, apart from the scorer tests, which need numpy and pandas and are skipped when either is missing. The tests also run with `python3 -B -m unittest discover -s environments/Omics_analysis/tests -p 'test_*.py'`.

The validator reads records, resolves paths and compares checksums; it never executes recovered code and never writes to the archive. The tests use small synthetic fixtures in a temporary directory and do not read the archived outputs. Together they show that the archive is internally consistent. They rerun no analysis, rescore nothing, and are not a scientific validation or proof of reproducibility. The current result of both commands is recorded under "Validation" in the [status](STATUS.md#validation), and the validator's rules are summarised in the [environment contract](ENVIRONMENT_SPEC.md#acceptance-and-failure-handling).

To have the validator also compare the pre-migration checksums in `migration_map.json` with git, fetch the branch that holds the migration base commit first (`git fetch origin saneeya/omic`); otherwise it reports that this comparison was skipped.

## Tasks and runs

| Task | Definition | Execution records |
|---|---|---|
| TASK-001-pbmc3k-qc-filtering | [PBMC3k quality control](tasks/TASK-001-pbmc3k-qc-filtering/task.md) | [RUN-20261101-001 run record](runs/TASK-001-pbmc3k-qc-filtering/RUN-20261101-001/run.json) · [result report](results/TASK-001-pbmc3k-qc-filtering/RUN-20261101-001/REPORT.md) |
| TASK-002-pbmc3k-clustering | [PBMC3k clustering](tasks/TASK-002-pbmc3k-clustering/task.md) | [RUN-20261101-001 run record](runs/TASK-002-pbmc3k-clustering/RUN-20261101-001/run.json) · [result report](results/TASK-002-pbmc3k-clustering/RUN-20261101-001/REPORT.md) |
| TASK-003-pbmc3k-annotation | [PBMC3k annotation](tasks/TASK-003-pbmc3k-annotation/task.md) | [RUN-20261102-001 run record](runs/TASK-003-pbmc3k-annotation/RUN-20261102-001/run.json) · [result report](results/TASK-003-pbmc3k-annotation/RUN-20261102-001/REPORT.md) |
| TASK-004-3kpbmc-celltype-annotation | [End-to-end PBMC3k annotation](tasks/TASK-004-3kpbmc-celltype-annotation/task.md) | [RUN-20261103-001 run](runs/TASK-004-3kpbmc-celltype-annotation/RUN-20261103-001/run.json) · [result](results/TASK-004-3kpbmc-celltype-annotation/RUN-20261103-001/REPORT.md); [RUN-20261103-002 run](runs/TASK-004-3kpbmc-celltype-annotation/RUN-20261103-002/run.json) · [result](results/TASK-004-3kpbmc-celltype-annotation/RUN-20261103-002/REPORT.md) |
| TASK-005-single-cell-stimulation-response | [Single-cell stimulation response](tasks/TASK-005-single-cell-stimulation-response/task.md) | [RUN-20261105-001 run](runs/TASK-005-single-cell-stimulation-response/RUN-20261105-001/run.json) · [result](results/TASK-005-single-cell-stimulation-response/RUN-20261105-001/REPORT.md); [RUN-20261116-002 run](runs/TASK-005-single-cell-stimulation-response/RUN-20261116-002/run.json) · [result](results/TASK-005-single-cell-stimulation-response/RUN-20261116-002/REPORT.md) |
| TASK-006-myeloid-progenitor-lineages | [Myeloid progenitor lineages](tasks/TASK-006-myeloid-progenitor-lineages/task.md) | [RUN-20261105-001 run](runs/TASK-006-myeloid-progenitor-lineages/RUN-20261105-001/run.json) · [result](results/TASK-006-myeloid-progenitor-lineages/RUN-20261105-001/REPORT.md); [RUN-20261116-002 run](runs/TASK-006-myeloid-progenitor-lineages/RUN-20261116-002/run.json) · [result](results/TASK-006-myeloid-progenitor-lineages/RUN-20261116-002/REPORT.md) |
| TASK-007-melanoma-tumor-ecosystem | [Melanoma tumor ecosystem](tasks/TASK-007-melanoma-tumor-ecosystem/task.md) | [RUN-20261105-001 run](runs/TASK-007-melanoma-tumor-ecosystem/RUN-20261105-001/run.json) · [result](results/TASK-007-melanoma-tumor-ecosystem/RUN-20261105-001/REPORT.md); [RUN-20261118-002 run](runs/TASK-007-melanoma-tumor-ecosystem/RUN-20261118-002/run.json) · [result](results/TASK-007-melanoma-tumor-ecosystem/RUN-20261118-002/REPORT.md) |
| TASK-008-dlpfc-spatial-domain-identification | [DLPFC spatial domains](tasks/TASK-008-dlpfc-spatial-domain-identification/task.md) | [RUN-20261105-001 run](runs/TASK-008-dlpfc-spatial-domain-identification/RUN-20261105-001/run.json) · [result](results/TASK-008-dlpfc-spatial-domain-identification/RUN-20261105-001/REPORT.md); [RUN-20261116-002 run](runs/TASK-008-dlpfc-spatial-domain-identification/RUN-20261116-002/run.json) · [result](results/TASK-008-dlpfc-spatial-domain-identification/RUN-20261116-002/REPORT.md) |
| TASK-009-glucocorticoid-response-bulk-rnaseq | [Glucocorticoid response](tasks/TASK-009-glucocorticoid-response-bulk-rnaseq/task.md) | [RUN-20261126-001 run](runs/TASK-009-glucocorticoid-response-bulk-rnaseq/RUN-20261126-001/run.json) · [result](results/TASK-009-glucocorticoid-response-bulk-rnaseq/RUN-20261126-001/REPORT.md) |
| TASK-010-macrophage-lps-bulk-rnaseq | [Macrophage LPS response](tasks/TASK-010-macrophage-lps-bulk-rnaseq/task.md) | [RUN-20261127-001 run](runs/TASK-010-macrophage-lps-bulk-rnaseq/RUN-20261127-001/run.json) · [result](results/TASK-010-macrophage-lps-bulk-rnaseq/RUN-20261127-001/REPORT.md) |

There are **15 included historical execution records**. Task 1 is the naming-convention pilot: folder `TASK-001-pbmc3k-qc-filtering`, stable metadata ID `TASK-001`, configuration `CFG-TASK-001`, run `RUN-20261101-001`, result `RESULT-RUN-20261101-001`, and benchmark `BM-001`. Tasks 01–04 `run_1` used GPT-6-sol; Task 04 `run_2` (`endtoend2`) used discoveryrsi (user-confirmed). Tasks 05–06 have confirmed `run_1 = gpt_6_sol` and `run_2 = discoveryrsi`; the same input files were provided for each run, based on user confirmation. Run 2 manifests link to preserved copies of those files under the Run 1 archive; that archive path is a snapshot reference, not a verified Run 2 execution path. The Run 2 analysis scripts remain unavailable. Task 07 and Task 08 `run_2` packages are included as `RUN-20261118-002` and `RUN-20261116-002`; DiscoveryRSI identity is user-confirmed. Task 09 and Task 10 used GPT-6-sol (user-confirmed). See each run's records for evidence and limits.

Across the recorded executions, Run 1 used GPT-6-sol and every Run 2 used DiscoveryRSI. A dash means that model has no run for that task; “not recorded” means the run exists but has no saved score. Task 04 shows like-for-like benchmark re-scores for both runs using the same five scored sections. The report section was not scored because its original grader implementation is unavailable, so these scores cover 0.90 of the benchmark weight and should not be compared with the original full Run 1 score of 0.974. The Task 07 and Task 08 Run 2 benchmark JSONs from the original benchmark folders were preserved unchanged in their corresponding result packages; their scores below come from those saved files and were not recomputed during this migration.

| Task | GPT-6-sol — Run 1 | DiscoveryRSI — Run 2 |
|---|---|---|
| TASK-001 — PBMC QC filtering | [RUN-20261101-001](results/TASK-001-pbmc3k-qc-filtering/RUN-20261101-001/evaluation/historical_metrics.json) — **1.000** | No Run 2 |
| TASK-002 — PBMC clustering | [RUN-20261101-001](results/TASK-002-pbmc3k-clustering/RUN-20261101-001/evaluation/historical_metrics.json) — **0.814** | No Run 2 |
| TASK-003 — PBMC annotation | [RUN-20261102-001](results/TASK-003-pbmc3k-annotation/RUN-20261102-001/evaluation/historical_metrics.json) — **0.975** | No Run 2 |
| TASK-004 — PBMC cell type annotation | [RUN-20261103-001 same-scope re-score](results/TASK-004-3kpbmc-celltype-annotation/RUN-20261103-001/evaluation/benchmark_result.json) — **0.971** (0.90 rubric weight; original full score **0.974** preserved) | [RUN-20261103-002 benchmark result](results/TASK-004-3kpbmc-celltype-annotation/RUN-20261103-002/evaluation/benchmark_result.json) — **0.956** (0.90 rubric weight) |
| TASK-005 — Stimulation response | [RUN-20261105-001](results/TASK-005-single-cell-stimulation-response/RUN-20261105-001/evaluation/historical_metrics.json) — **0.878** | [RUN-20261116-002](results/TASK-005-single-cell-stimulation-response/RUN-20261116-002/evaluation/historical_metrics.json) — **0.928** |
| TASK-006 — Myeloid progenitor lineages | [RUN-20261105-001](results/TASK-006-myeloid-progenitor-lineages/RUN-20261105-001/evaluation/historical_metrics.json) — **0.802** | [RUN-20261116-002](results/TASK-006-myeloid-progenitor-lineages/RUN-20261116-002/evaluation/historical_metrics.json) — **0.762** |
| TASK-007 — Melanoma tumor ecosystem | [RUN-20261105-001](results/TASK-007-melanoma-tumor-ecosystem/RUN-20261105-001/evaluation/historical_metrics.json) — **0.692** | [RUN-20261118-002](results/TASK-007-melanoma-tumor-ecosystem/RUN-20261118-002/evaluation/historical_metrics.json) — **0.423** |
| TASK-008 — DLPFC spatial domains | [RUN-20261105-001](results/TASK-008-dlpfc-spatial-domain-identification/RUN-20261105-001/evaluation/historical_metrics.json) — **0.580** | [RUN-20261116-002](results/TASK-008-dlpfc-spatial-domain-identification/RUN-20261116-002/evaluation/historical_metrics.json) — **0.487** |
| TASK-009 — Glucocorticoid response | [RUN-20261126-001](results/TASK-009-glucocorticoid-response-bulk-rnaseq/RUN-20261126-001/evaluation/historical_metrics.json) — **0.905** | No Run 2 |
| TASK-010 — Macrophage LPS response | [RUN-20261127-001](results/TASK-010-macrophage-lps-bulk-rnaseq/RUN-20261127-001/evaluation/historical_metrics.json) — **0.967** | No Run 2 |

Scores use task-specific benchmark definitions and should only be compared within the same task. Task 04's re-scores apply the same five sections to both runs; their exact section scores, scored weight, evaluator code hashes, reference hashes and output hashes are in the linked JSON files. The five Run 1 section scores exactly reproduce the saved Run 1 section values. The original full Run 1 evaluation remains preserved at `evaluation/historical_metrics.json`. For Tasks 07 and 08 Run 2, `evaluation/historical_metrics.json` is the unchanged historical benchmark result JSON migrated from `benchmark/07_melanoma_tumor_ecosystem/benchmark_result_run2.json` and `benchmark/08_dlpfc_spatial_domain_identification/benchmark_result_run2.json`, respectively; the original-to-current paths and checksums are recorded in [`migration_map.json`](migration_map.json).

Each `evaluation/` folder also holds an `evaluation.json`: a manual four-stage evaluation (hypothesis generation, workflow planning, workflow execution, outcome) added after the migration. The `outcome` stage uses the saved benchmark score above, multiplied by 10. These are human judgements of the saved reports and outputs. They were not produced by rerunning any analysis, and the structural checks do not validate them.

Task 08 Run 2: the saved score's recorded input checksums do not match the archived output files for that run (the archive holds 7 domains, the saved metrics describe 14). Treat that score as historical and unverified until the scored files are located.

## Reproduction and evidence limits

Read the run record, input manifest and script manifest before rerunning anything. Recovered scripts are historical snapshots; machine-specific paths have been removed, and scripts that had fixed input/output locations use portable relative defaults or `OMICS_INPUT_FILE` / `OMICS_OUTPUT_DIR` environment variables. Review each script before running it in a separate working directory because it may overwrite outputs. Portable `profile://` references in manifests and migration records identify a source profile and a path relative to that profile; they are provenance labels, not filesystem paths. Large inputs that are byte-identical across runs are stored once and referenced by checksum; the sizes and reasons for keeping every large file are in the [storage review](MIGRATION.md#large-datasets-and-storage). For Task 05 and Task 06 Run 2, the same input files as Run 1 were provided to the agent, based on user confirmation. The manifests point to preserved copies in the Run 1 archive for traceability; the actual Run 2 input directory is unknown. Run 2 analysis scripts remain unavailable, so the exact workflow cannot be reproduced from the archived packages alone. Record future reruns under new run IDs rather than replacing history.

Keep `benchmark/` and evaluator scripts out of a task-solving agent's workspace. References and hidden labels are evaluation-only. Saved scores are historical and were not recomputed. Report-dependent PBMC scoring is unavailable; task 01's QC-only rubric is unaffected; see the [PBMC scorer guide](benchmark/evaluation/pbmc3k_benchmark/scripts_pbmc3k_benchmark_README.md).

The current GitHub [repository conventions](https://github.com/boltzmannlabs/science-environments/blob/main/README.md) are newer than this checkout's root README. Historical artifact names are documented in provenance; apply the current mandatory naming convention to new generated artifacts. See [remaining gaps](STATUS.md).

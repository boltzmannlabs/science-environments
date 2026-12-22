# Proteomics Analysis Benchmarks

A collection of seven label-free proteomics analysis tasks, their benchmark evaluators, and example analysis outputs. The tasks cover common steps in quantitative proteomics, from processing protein and peptide intensity tables to differential abundance analysis.

## Start here

- [Task catalogue](tasks/README.md)
- [Status and remaining work](STATUS.md)
- [Models and tools](MODELS_AND_TOOLS.md)
- [Benchmark organization](benchmark/README.md)

## Tasks

| Task | Analysis | Input data |
| --- | --- | --- |
| TASK-001-proteomics-synthetic-imputation | Synthetic LFQ quality control, log2 transformation, and missing-value imputation | Included in `tasks/TASK-001-proteomics-synthetic-imputation/` |
| TASK-002-proteomics-synthetic-normalization | Synthetic LFQ log2 transformation, sample normalization, and imputation | Included in `tasks/TASK-002-proteomics-synthetic-normalization/` |
| TASK-003-proteomics-synthetic-differential-expression | Differential abundance analysis of normalized synthetic LFQ data | Included in `tasks/TASK-003-proteomics-synthetic-differential-expression/` |
| TASK-004-proteomics-synthetic-protein-quantification | Protein abundance estimation from peptide-level LFQ data | Included in `tasks/TASK-004-proteomics-synthetic-protein-quantification/` |
| TASK-005-proteomics-end-to-end-mixed-proteome | Mixed human/*E. coli* benchmark: high versus low spike-in | Included in `tasks/TASK-005-proteomics-end-to-end-mixed-proteome/` |
| TASK-006-proteomics-end-to-end-real-world-qc | Real-world-style QC and differential abundance analysis, including sample issues | Included in `tasks/TASK-006-proteomics-end-to-end-real-world-qc/` |
| TASK-007-proteomics-end-to-end-spike-in-low-abundance | UPS1 low-abundance spike-in comparisons across three contrasts | Included in `tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/` |

Each task directory contains a `task.md` describing the experiment, expected outputs, and analysis constraints. The benchmark directory separates definitions, evaluation code, and task-specific truth/reference assets; saved benchmark reports are in the result packages. The results directory contains agent-produced analysis artifacts, manifests, and reports, separated by task and run.

## Initial task identifier migration

On 2026-12-03, task directory prefixes `01`–`07` were changed to `TASK-001`–`TASK-007` consistently under `tasks/`, `results/`, and `benchmark/`. At that stage, the remaining directory names and existing run labels were retained. The numeric task labels in historical reports refer to these same tasks.

| Original directory | Intermediate directory after the first migration |
| --- | --- |
| `01_proteomics_synthetic_imputation` | `TASK-001_proteomics_synthetic_imputation` |
| `02_proteomics_synthetic_normalization` | `TASK-002_proteomics_synthetic_normalization` |
| `03_proteomics_synthetic_differential_expression` | `TASK-003_proteomics_synthetic_differential_expression` |
| `04_proteomics_synthetic_protein_quantification` | `TASK-004_proteomics_synthetic_protein_quantification` |
| `05_proteomics_end_to_end_mixed_proteome` | `TASK-005_proteomics_end_to_end_mixed_proteome` |
| `06_proteomics_end_to_end_real_world_qc` | `TASK-006_proteomics_end_to_end_real_world_qc` |
| `07_proteomics_end_to_end_spike_in_low_abundance` | `TASK-007_proteomics_end_to_end_spike_in_low_abundance` |

## Repository layout

`<task-folder>` denotes the full name, such as `TASK-001-proteomics-synthetic-imputation`; `<run-id>` denotes a dated execution ID.

```text
proteomics_analysis/
├── README.md
├── ENVIRONMENT_SPEC.md
├── STATUS.md
├── MODELS_AND_TOOLS.md
├── tasks/<task-folder>/
│   ├── task.md
│   └── <input dataset>
├── runs/<task-folder>/<run-id>/
│   ├── run.json
│   ├── input_manifest.json
│   ├── script_manifest.json
│   ├── execution_evidence.json
│   └── logs/execution_events.jsonl
├── scripts/<task-folder>/<run-id>/
├── results/<task-folder>/<run-id>/
│   ├── REPORT.md
│   ├── provenance.json
│   ├── artifacts/
│   └── evaluation/
│       ├── benchmark_results_run_<n>.json
│       └── evaluation.json
├── tests/
│   ├── README.md
│   ├── validate_archive.py
│   └── post_record_changes.json
└── benchmark/
    ├── README.md
    ├── SCORING.md
    ├── definitions/<task-folder>/
    ├── reference_data/<task-folder>/
    └── evaluation/<task-folder>/
```

`tests/` holds the archival validation script, which checks that the records, checksums and links in this archive agree. It does not rerun any analysis or benchmark; see [tests/README.md](tests/README.md).

The same full task-folder name is used beneath `tasks/`, `runs/`, `scripts/`, `results/`, and each benchmark component. The full descriptive task ID is also the `task_id` value in metadata, matching its folder name exactly. Saved outputs are grouped under `artifacts/`; saved benchmark scores (`benchmark_results_run_<n>.json`) and the manual process evaluation (`evaluation.json`) are in each run's `evaluation/` directory. The [migration map](runs/migration_map.json) records old/new paths and preservation evidence.

The former short IDs below are retained only as historical aliases. Current records use the full descriptive task ID.

| Former short ID | Current descriptive task ID and folder |
| --- | --- |
| TASK-001 | `TASK-001-proteomics-synthetic-imputation` |
| TASK-002 | `TASK-002-proteomics-synthetic-normalization` |
| TASK-003 | `TASK-003-proteomics-synthetic-differential-expression` |
| TASK-004 | `TASK-004-proteomics-synthetic-protein-quantification` |
| TASK-005 | `TASK-005-proteomics-end-to-end-mixed-proteome` |
| TASK-006 | `TASK-006-proteomics-end-to-end-real-world-qc` |
| TASK-007 | `TASK-007-proteomics-end-to-end-spike-in-low-abundance` |

See [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) for the recommended Python environment and task-specific package requirements.

## Results

The legacy Run 1 (`run_1`) label identifies **gpt-6-sol** executions, and Run 2 (`run_2`) identifies **discoveryrsi** executions, both with the same agent framework. Result directories now use the dated run IDs listed below.

Each task has two archived executions. These results compare individual executions and should not be interpreted as a definitive model ranking.

Analysis outputs are organized under `results/<task-folder>/<run-id>/artifacts/`. Each result package also provides `REPORT.md`, `provenance.json`, and saved scores under `evaluation/`. Depending on the task, these include processed log2 matrices, differential abundance tables, protein-level quantification matrices, quality-control tables, `run_manifest.json` metadata, and `analysis_report.txt` summaries.

The matching evaluator reports are stored under `results/<task-folder>/<run-id>/evaluation/`, retaining the historical basenames `benchmark_results_run_1.json` and `benchmark_results_run_2.json`. These JSON files contain benchmark scores and diagnostics; they are evaluation outputs, not reference data used to score the other run.

The manifests record processing choices and bookkeeping counts. The reports describe key assumptions and limitations. Treat these as example analyses: they are not a substitute for reviewing the data, assumptions, and task-specific evaluation criteria.

### Execution records and analysis scripts

[Execution records](runs/README.md) now link all 14 dated runs to their tasks, models, UTC timing evidence, input checksums, archived code, saved output manifests, and saved benchmark reports. [Archived scripts](scripts/README.md) include public copies of historical scripts and recovered execution cells for runs that did not save standalone scripts.

The event logs are reconstructed message indexes, not original terminal stdout/stderr logs. Public scripts use repository-relative input paths and write new outputs under `work/<task-folder>/<run-id>/artifacts/` by default, with optional environment overrides. Persistent-interpreter and runtime dependencies still require review. No scientific analysis or benchmark score was recomputed to make these public-copy changes.

Historical settings are in the result manifests, reports and archived scripts. Exact resolved runtime settings and environment snapshots are not available for every execution.

### Public copies and provenance

Private account, workspace and execution identifiers are omitted from public records. Script copies have path/setup adjustments, and three saved analysis reports have input-path text replaced with repository-relative references. Data tables, numerical analysis outputs, saved benchmark JSON and evaluator code retain their contents. Original and published hashes are distinguished in manifests/provenance; private originals are retained outside the published repository without exposing their locations. Changed public-copy hashes describe these adjustments, not a new scientific execution.

### Benchmark results

The scores below are copied from the saved benchmark JSON reports; evaluators were not rerun to build this table. Run IDs link to result reports, and scores link to the corresponding historical evaluation report. All 14 saved reports record a passed validation gate.

| Task | Run ID | Model | Score (0–1) |
| --- | --- | --- | ---: |
| TASK-001-proteomics-synthetic-imputation | [RUN-20261111-001](results/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/REPORT.md) | gpt-6-sol | [1.0000](results/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/evaluation/benchmark_results_run_1.json) |
| TASK-001-proteomics-synthetic-imputation | [RUN-20261118-001](results/TASK-001-proteomics-synthetic-imputation/RUN-20261118-001/REPORT.md) | discoveryrsi | [0.9953](results/TASK-001-proteomics-synthetic-imputation/RUN-20261118-001/evaluation/benchmark_results_run_2.json) |
| TASK-002-proteomics-synthetic-normalization | [RUN-20261111-002](results/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/REPORT.md) | gpt-6-sol | [1.0000](results/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/evaluation/benchmark_results_run_1.json) |
| TASK-002-proteomics-synthetic-normalization | [RUN-20261118-002](results/TASK-002-proteomics-synthetic-normalization/RUN-20261118-002/REPORT.md) | discoveryrsi | [0.9886](results/TASK-002-proteomics-synthetic-normalization/RUN-20261118-002/evaluation/benchmark_results_run_2.json) |
| TASK-003-proteomics-synthetic-differential-expression | [RUN-20261112-003](results/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/REPORT.md) | gpt-6-sol | [1.0000](results/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/evaluation/benchmark_results_run_1.json) |
| TASK-003-proteomics-synthetic-differential-expression | [RUN-20261118-003](results/TASK-003-proteomics-synthetic-differential-expression/RUN-20261118-003/REPORT.md) | discoveryrsi | [0.8534](results/TASK-003-proteomics-synthetic-differential-expression/RUN-20261118-003/evaluation/benchmark_results_run_2.json) |
| TASK-004-proteomics-synthetic-protein-quantification | [RUN-20261112-004](results/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004/REPORT.md) | gpt-6-sol | [1.0000](results/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004/evaluation/benchmark_results_run_1.json) |
| TASK-004-proteomics-synthetic-protein-quantification | [RUN-20261118-004](results/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/REPORT.md) | discoveryrsi | [0.3026](results/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/evaluation/benchmark_results_run_2.json) |
| TASK-005-proteomics-end-to-end-mixed-proteome | [RUN-20261112-005](results/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/REPORT.md) | gpt-6-sol | [0.9998](results/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/evaluation/benchmark_results_run_1.json) |
| TASK-005-proteomics-end-to-end-mixed-proteome | [RUN-20261118-005](results/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/REPORT.md) | discoveryrsi | [0.3677](results/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/evaluation/benchmark_results_run_2.json) |
| TASK-006-proteomics-end-to-end-real-world-qc | [RUN-20261112-006](results/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/REPORT.md) | gpt-6-sol | [0.8434](results/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/evaluation/benchmark_results_run_1.json) |
| TASK-006-proteomics-end-to-end-real-world-qc | [RUN-20261118-006](results/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/REPORT.md) | discoveryrsi | [0.1576](results/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/evaluation/benchmark_results_run_2.json) |
| TASK-007-proteomics-end-to-end-spike-in-low-abundance | [RUN-20261112-007](results/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/REPORT.md) | gpt-6-sol | [0.9923](results/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/evaluation/benchmark_results_run_1.json) |
| TASK-007-proteomics-end-to-end-spike-in-low-abundance | [RUN-20261118-007](results/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/REPORT.md) | discoveryrsi | [0.2541](results/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/evaluation/benchmark_results_run_2.json) |

Model labels identify the recorded model family or identifier for each execution. `discoveryrsi` is a recorded alias; an exact checkpoint is not independently established for that label.

Scores range from 0 to 1 and use task-specific rubrics. Compare runs within the same task; scores across different tasks are not directly interchangeable. A score of 1 does not necessarily mean perfect scientific accuracy. Each row represents a single execution; see the [scoring guide](benchmark/SCORING.md) for metric definitions and limitations.

### Manual process evaluations

Each run's `evaluation/` folder also contains `evaluation.json`, a manual review of the run in four stages: hypothesis generation, workflow planning, workflow execution and outcome. Each stage has a classification (1 = adequate, 0 = missing or inadequate) and a regression score from 0 to 10.

The outcome score is the saved benchmark score × 10, to one decimal. The other three stages are reviewer judgements based on the task definition, the run's report, artifacts, scripts and logs, with the archived scripts rerun on the preserved inputs where possible.

These evaluations are separate from the benchmark reports (`benchmark_results_run_<n>.json`), and they were added after the runs were archived, so they are not listed in `provenance.json`. For `TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007`, the saved benchmark score (0.2541) could not be reproduced from the archived artifacts, which score 0 when re-evaluated, so its outcome score is provisional.

### Run identifiers

On 2026-12-03, result directories were renamed from `run_1` and `run_2` to `RUN-YYYYMMDD-NNN`, using the UTC execution date recovered from the original task-request and completion session messages. `NNN` is the three-digit task number, not the old run number. Both messages fall on the listed date for every execution.

The following mapping applies beneath each task directory in `results/`. Historical benchmark filenames retain their `run_1`/`run_2` labels and correspond to the respective columns below.

| Task | Previous `run_1` directory → current ID | Previous `run_2` directory → current ID |
| --- | --- | --- |
| TASK-001-proteomics-synthetic-imputation | [RUN-20261111-001](results/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/REPORT.md) | [RUN-20261118-001](results/TASK-001-proteomics-synthetic-imputation/RUN-20261118-001/REPORT.md) |
| TASK-002-proteomics-synthetic-normalization | [RUN-20261111-002](results/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/REPORT.md) | [RUN-20261118-002](results/TASK-002-proteomics-synthetic-normalization/RUN-20261118-002/REPORT.md) |
| TASK-003-proteomics-synthetic-differential-expression | [RUN-20261112-003](results/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/REPORT.md) | [RUN-20261118-003](results/TASK-003-proteomics-synthetic-differential-expression/RUN-20261118-003/REPORT.md) |
| TASK-004-proteomics-synthetic-protein-quantification | [RUN-20261112-004](results/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004/REPORT.md) | [RUN-20261118-004](results/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/REPORT.md) |
| TASK-005-proteomics-end-to-end-mixed-proteome | [RUN-20261112-005](results/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/REPORT.md) | [RUN-20261118-005](results/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/REPORT.md) |
| TASK-006-proteomics-end-to-end-real-world-qc | [RUN-20261112-006](results/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/REPORT.md) | [RUN-20261118-006](results/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/REPORT.md) |
| TASK-007-proteomics-end-to-end-spike-in-low-abundance | [RUN-20261112-007](results/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/REPORT.md) | [RUN-20261118-007](results/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/REPORT.md) |

## Reproducing or evaluating an analysis

There is no single project-wide runner or dependency lockfile. Work through one task at a time:

1. Read the task's `task.md` and check that its required input data are available.
2. Select `results/<task-folder>/<run-id>/REPORT.md` using the [run identifier table](#run-identifiers) and inspect its run/provenance links and saved output files under `artifacts/`. Analysis scripts are not required to score completed outputs.
3. Install the evaluator dependencies described in [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md).
4. Run `benchmark/evaluation/<task-folder>/evaluation.py`, pointing `--results` at the selected run's `artifacts/` folder and, where required, `--truth` at `benchmark/reference_data/<task-folder>/`. Tasks 01–04 and 06 also require `--truth`; Tasks 05 and 07 derive truth from input annotations and experiment design. See [SCORING.md](benchmark/SCORING.md#running-an-evaluation) for commands and input paths.

All seven task input files are included in their respective task directories. A complete evaluation may still require evaluation assets specified by the evaluator. Follow the constraints in each `task.md` when using benchmark data.

## Scoring and interpretation

Each task receives a score between **0 and 1**. Evaluators first check required files, schemas, identifiers, and task-specific validity conditions. A mandatory validation failure produces an overall score of **0** before performance components are calculated. Outputs that pass are scored using a task-specific weighted combination of scientific performance and consistency checks.

Many scientific-performance components are **relative to reference methods or pipelines**. Both the agent output and reference outputs are assessed against ground truth: hidden values or labels for synthetic data, or known sample composition for the real-data benchmarks. The agent is then credited according to its performance relative to the reference standard; it does not need to reproduce the reference's exact output. Reference methods are computed during evaluation, rather than using the example agent outputs in `results/` as the standard.

For example, some error-based components use:

```text
component score = (baseline error - agent error) / (baseline error - reference error)
```

The result is clipped to the range 0–1. Other components compare detection or ranking performance with a reference, while format, bookkeeping, sample handling, and false-discovery checks use direct rules or tolerances. There is no single formula shared by every component.

**A score of 1.0 does not necessarily mean perfect accuracy or complete detection.** It can mean that an analysis matched or exceeded the reference standard. Excessive false discoveries can reduce both the false-discovery-control component and detection credit. Optional `analysis_report.txt` files are recorded but do not affect scores.

Read each `benchmark_results_run_1.json` or `benchmark_results_run_2.json` alongside its aggregate score: it records validation outcomes, component scores, weights, and task-specific diagnostics. Compare absolute metrics such as RMSE, precision, recall, and observed false-discovery proportion as well as the overall score.

See the [scoring guide](benchmark/SCORING.md) for benchmark file descriptions, task-specific metrics and weights, reference methods, and evaluation commands. The evaluator and helper code remain the source of truth for the exact calculations.

## Data and interpretation

These analyses use mass-spectrometry protein or peptide intensity measurements. Missing values may reflect nondetection, protein groups may map to multiple proteins, and small replicate counts limit statistical certainty. Normalization, filtering, and imputation choices can change results; consult each task's report and manifest before interpreting its output.

# Benchmarks — definitions, run lineage and comparison

This directory holds the **benchmark definitions, evaluation criteria, the run lineage
and the comparison tables**. Recorded outputs live in [results/](../results/README.md).
No heuristic rule, missing-feature imputation or surrogate endpoint was added. A
completed model benchmark is **not** validation of the full design application and not
experimental safety; scientifically material limitations (weak transfer, source-protocol
differences, label-threshold semantics) stay attached to every result.

## Where to start

- **[BENCHMARK_RUNS.md](BENCHMARK_RUNS.md)** — the run registry. What each of the four
  runs did, what was wrong with it, why the next was needed, how Run-4 compares with
  the runs before it, and a table linking every execution to its task, configuration,
  run metadata and results.
- **A task page** (below) — for one task: the published reference, the results of every
  run side by side, and what changed between runs.

## Run lineage at a glance

| Run | Date | What it is | Status |
| --- | --- | --- | --- |
| Run-1 | 2026-11-10 | One knockout workflow and one benchmark (single exposed cohort) | Historical |
| Run-2 | 2026-11-12 | Validated benchmark campaign; example records for all 13 tasks | Historical; evidence retained |
| Run-3 | 2026-11-12 | Metrics re-executed on Run-2's retained predictions | Historical |
| Run-4 | 2026-11-12 | Completed-only registry; fresh native inference verified identical | **Active** |

Run-4 is the active publication, but it holds seven evaluations, not thirteen tasks. Its
point estimates equal Run-2's and Run-3's: what it adds is repeat inference and a registry
that contains only completed native-model evaluations. The earlier runs are the evidence
for everything Run-4 does not cover. Details: [how to read a run number](BENCHMARK_RUNS.md#how-to-read-a-run-number).

## Registry

The seven completed native-model/endpoint evaluations.

| Benchmark | Model | Evidence | Used by tasks |
| --- | --- | --- | --- |
| 001 | RS3 Sequence held-out activity | [Report](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/REPORT.md) | 001 · 002 · 011 |
| 002 | CRISPRon v1 external activity | [Report](../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/REPORT.md) | 001 · 002 · 011 |
| 003 | CFD2016 experimentally assayed specificity | [Report](../results/benchmarks/003_CFD2016/Run-4_2026-11-12/REPORT.md) | 002 · 003 |
| 004 | BE-Hive BE4 any-edit efficiency | [Report](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/REPORT.md) | 004 · 005 |
| 005 | PRIDICT2.0 published grouped OOF outcomes | [Report](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/REPORT.md) | 004 · 006 |
| 006 | DeepPrime base fixed test | [Report](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/REPORT.md) | 004 · 006 |
| 007 | RFcombined published-method refit evaluation | [Report](../results/benchmarks/007_RFcombined/Run-4_2026-11-12/REPORT.md) | 009 |

Scope and limitation details per benchmark: [BENCHMARK_RUNS.md](BENCHMARK_RUNS.md#per-benchmark-scope-and-limitations).
Machine-readable ledger (drives `tests/test_completed_benchmarks.py` and
`tests/validate_spec.py` check 8): [completed_benchmarks.json](completed_benchmarks.json)
(+ [CSV](completed_benchmarks.csv)).

## Task benchmarks

Every task has a page. A page gives the evaluation definition and limits where a
completed evaluation exists, and in every case a **Run history and comparison** section:
the published reference, a run table, the cross-run results, and what they do and do not
show.

| Task | Page | Latest evidence |
| --- | --- | --- |
| 001 | [crispr_design_general](001_crispr_design_general/README.md) | Shared Cas9 components, Run-4; routing accuracy not measured |
| 002 | [crispr_knockout](002_crispr_knockout/README.md) | Workflow (Run-1) and three completed evaluations (Run-4) |
| 003 | [crispr_therapeutic-in-vivo](003_crispr_therapeutic-in-vivo/README.md) | Specificity component only, Run-4 |
| 004 | [crispr_variant-correction](004_crispr_variant-correction/README.md) | Three model components, Run-4 |
| 005 | [crispr_base-editing](005_crispr_base-editing/README.md) | BE-Hive BE4 external test, Run-4 (weak transfer) |
| 006 | [crispr_prime-editing](006_crispr_prime-editing/README.md) | PRIDICT2.0 and DeepPrime, Run-4 |
| 007 | [crispr_regulation](007_crispr_regulation/README.md) | CRISPRi window component test, Run-2; no completed evaluation |
| 008 | [crispr_epigenome-editing](008_crispr_epigenome-editing/README.md) | Blocked in every run; no evaluation |
| 009 | [crispr_rna-targeting-cas13](009_crispr_rna-targeting-cas13/README.md) | RFcombined refits, Run-2; verified in Run-4 |
| 010 | [crispr_diagnostics](010_crispr_diagnostics/README.md) | Numeric author-score replay, Run-3; not native inference |
| 011 | [crispr_library-screen-design](011_crispr_library-screen-design/README.md) | Shared Cas9 guide metrics, Run-4; not screen validation |
| 012 | [crispr_plant-editing](012_crispr_plant-editing/README.md) | Author-score replay, Run-2; task inactive |
| 013 | [crispr_microbial](013_crispr_microbial/README.md) | Author-score replay, Run-2; not native inference |

Evaluation definitions are numbered by the completed benchmark id (001–007) where one
exists and live on the page of the task that owns them; other tasks' pages link to them.
For the five tasks without a completed evaluation the definition is numbered by task and
marked as not in the registry. Shared evaluations reference the same execution records
and are not independent task replications.

## How the comparison tables are built

The numbers in the comparison tables are not typed by hand.
[scripts/benchmarks/build_run_comparison.py](../scripts/benchmarks/build_run_comparison.py)
reads the metric files that each run recorded and writes
[run_comparison.csv](run_comparison.csv) (one row per recorded measurement, each naming
its source file) and the tables between `run_comparison` markers in the pages.
[run_registry.json](run_registry.json) is the curated companion: runs, executions,
per-task links, published references. Running the script with `--check` fails if the
committed tables or CSV drift from the recorded evidence; `tests/test_run_traceability.py`
runs that check and verifies every link in the registry.

## Layout and provenance

Execution outputs live at `../results/benchmarks/00N_<Model>/Run-4_2026-11-12/`:
reports, predictions, metrics, benchmark records, execution logs and exact
protocol/model snapshots. Original execution scripts are under
`../scripts/benchmarks/00N_<Model>/`. Fresh native-inference retries completed for RS3,
BE-Hive, PRIDICT2.0, DeepPrime and CFD (predictions verified identical at saved
precision); CRISPRon and RFcombined retain their already-completed native runs.
Confidence intervals use declared resampling units; repeated use of the same measured
labels is reproducibility evidence, not a new independent replication.

All copied scientific files are bound by [PROVENANCE.json](../results/benchmarks/PROVENANCE.json) /
[PROVENANCE.sha256](../results/benchmarks/PROVENANCE.sha256) (source and destination SHA-256). Large
datasets, weights and environments remain at indexed source locations — this is not a
self-contained portable distribution.

## Relationship to earlier evidence

The Run-1 to Run-3 evidence — fresh inference and protocols from Run-2, the
cluster-aware metric execution from Run-3, author-score replays, the component test, and
the superseded and rejected variants — is preserved under
[execution_history/](../execution_history/before_completed_only_20261112T061830Z/README.md).
It was
all 269 inventoried files match their recorded SHA-256. The archive was removed from the
repository in a later commit whose message describes work on a different environment
(`ff7234f`) and has been restored byte-for-byte from the commit before it. The archive is
read-only history: none of it is promoted into the registry above, and every comparison
table cites it. No wet-lab validation or calibrated design-gate freeze is claimed
anywhere in this package.

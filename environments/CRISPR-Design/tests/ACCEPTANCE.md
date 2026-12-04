# Acceptance and validation plan

Four validation layers: package validation (structure/links/schemas), run-traceability
validation (registry links, archive, comparison tables), executed-run validation (Run-1
artifacts), and completed-benchmark publication integrity. Active benchmark evidence is
the [completed-only registry](../benchmark/BENCHMARK_RUNS.md) — seven completed
native-model/endpoint evaluations; model benchmarks do not establish full
design-application validation. The Run-1 to Run-3 evidence is preserved in the
[historical archive](../results/HISTORY.md#historical-archive) and is read-only history.

## Specification-package checks

Run `python3 tests/validate_spec.py` from the environment directory (stdlib only). It
records actual results to [validation.json](validation.json):

| # | Check | What it verifies |
| --- | --- | --- |
| 1 | `files` | core files present; 13 example briefs ↔ 13 task files, number-first naming aligned |
| 2 | `tasks` | 13 task MDs: house sections present (Description · Target · Design Constraints · Required Execution Steps · Expected Output · Constraints · Important Instructions), steps tables, task-index entries in tasks/README, per-task example-brief reference and benchmark-status statement |
| 3 | `schemas` | 2 JSON schemas well-formed; application enum = 12 modalities; weights have 4 bounded dimensions; candidate spacer pattern present |
| 4 | `examples` | all 13 example briefs validate against requirement_brief.schema.json (required fields, enums, weight ranges [0,1], additionalProperties) |
| 5 | `yaml_invariants` | environment.yaml: environment_id, 10 active applications, diagnostics review-only, plant inactive, draft-thresholds path resolves, 5 modes present |
| 6 | `thresholds` | draft gates carry provenance from the declared set; version is 0.1-draft; no_freeze_without calibration list present |
| 7 | `cross_references` | every relative markdown/JSON link in README, ENVIRONMENT_SPEC, MODELS_AND_TOOLS, tasks, benchmark docs resolves to a real file |
| 8 | `benchmark_docs` | completed-only registry: completed_benchmarks.json has 7 COMPLETED entries, each report present, no heuristic/surrogate scores, no partial/planning placeholders in benchmark/README or BENCHMARK_RUNS |
| 9 | `honesty_markers` | README/STATUS/spec carry the maturity and boundary statements (partial workflows + executed model benchmarks; no wet-lab validation); task run dirs use Run-<number>_<YYYY-MM-DD> with actual briefs; benchmark outputs are separate under results/benchmarks/ |
| 10 | `runtime_probe` | probe_backends.py parses, BACKENDS map non-empty, stage dependency map consistent; probe runs without exception (findings are data) |

These checks validate **this specification package** on structural fixtures only. They
do not validate external backends, model predictions, database access or editing
efficacy.

## Run-traceability checks

Run `python3 tests/test_run_traceability.py` (stdlib only). It records results to
[run_traceability_validation.json](run_traceability_validation.json):

| # | Check | What it verifies |
| --- | --- | --- |
| 1 | `registry_structure` | run_registry.json: four campaigns in order, each with a configuration delta vs the prior run and stated drawbacks; unique execution ids; 13 task records |
| 2 | `execution_links` | every execution links a task, at least one configuration file, run metadata, a report and metrics; definition anchors resolve; script links resolve |
| 3 | `run_directories_registered` | every `Run-*_*` directory under results/ and execution_history/ is named in the registry |
| 4 | `active_agrees_with_ledger` | the seven ACTIVE executions match completed_benchmarks.json on run id, tasks, title and report |
| 5 | `task_pages` | 13 benchmark pages: task-definition, result-record, Run-2 and Run-3 links present, and a run table with exactly Run-1..Run-4 rows |
| 6 | `published_references` | each published value is recorded in the file the registry claims records it; matched comparators are identified as such |
| 7 | `external_evidence` | source-workspace records are identified by SHA-256; those present on the machine match |
| 8 | `archive_integrity` | all 269 inventoried archive files match their recorded SHA-256 |
| 9 | `campaign_provenance` | all 399 Run-2 campaign artifacts match their recorded SHA-256 (directly or via the archive root) |
| 10 | `comparison_rows` | run_comparison.csv: unique keys, every row names an existing recorded file, derivations declared, values numeric |
| 11 | `run4_reproduces_prior_runs` | all 18 Run-4 correlation rows equal the Run-3 rows exactly (n, value, both interval bounds) |
| 12 | `tables_rebuild` | the comparison CSV and all table blocks rebuild identically from the recorded evidence (`build_run_comparison.py --check`) |
| 13 | `document_links` | every link in the benchmark pages and the history note resolves, including heading anchors |

These checks show that the evidence is **linked and reproducible from its recorded
files**. They do not rerun model inference and are not scientific validation; a value
that reproduces across runs is reproducibility evidence, not an independent replication.

## Runtime behavior tests

- **Executed-run validation:** `python3 tests/test_first_run.py [run_dir]` validates the
  Run-1 task-002 artifacts — structure, coordinate integrity (independent re-extraction),
  scorer determinism, the Lindel regression anchor, off-target positive/negative
  controls, cross-endpoint sanity, DRAFT-gate conformance and provenance. Current state:
  stage-1 checks pass (coordinate integrity, Lindel anchor, cross-endpoint sanity); the
  stage-2-dependent checks fail on file presence because the stage-2 outputs were not
  retained in the repo copy (see [runtime contracts](../src/CONTRACTS.md)).
- **Liveness probe:** `python3 src/probe_backends.py` reports backend presence,
  never scores; run before every execution.
- **Publication integrity:** `python3 tests/test_completed_benchmarks.py` (requires
  pandas/scipy/sklearn and the indexed source data roots) — completed-only scope,
  copied-artifact hashes (48 destinations and 48 sources), fresh-native-inference
  verification, independent metric recomputation, active-link resolution and
  archived-history preservation. All six checks pass with the historical archive
  restored; results to
  [completed_benchmarks_validation.json](completed_benchmarks_validation.json).

## Scientific validation status

- **Curation verification** — every tool/benchmark claim traced to a primary source
  during the 2026-11-10 sweep; misattributions corrected and recorded
  ([research notes](../../../research/CRISPR-Design/research-notes.md)).
- **Local backend evidence** — inherited from the prior KIF11 CRISPR-KO run (crisprScore
  stack installed; Lindel interface test PASS; Bowtie/GRCh38 index built), re-probed on
  demand by `src/probe_backends.py`; first end-to-end execution recorded in Run-1.
- **Executed benchmarks are endpoint-level** — the completed-only registry validates
  model endpoints on public measured labels; it does not validate any full design
  application, and no wet-lab validation exists. Five tasks (007, 008, 010, 012, 013)
  have no completed evaluation in the active registry; unexecuted evaluation slots
  remain `NOT_EXECUTED` by design, and remaining benchmark arms are tracked as backlog
  in [STATUS](../STATUS.md).
- For repository release: link the contribution issue and complete the PR/review process
  per [CONTRIBUTING](../../../CONTRIBUTING.md).

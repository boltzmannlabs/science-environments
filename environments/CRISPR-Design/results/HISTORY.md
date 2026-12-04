# Execution history and evidence availability

## Run names

Run directories use `Run-<number>_<YYYY-MM-DD>`. Numbers identify the original
campaigns; moving files does not create a new execution or restart numbering.

| Run | Date | What it holds | Where |
| --- | --- | --- | --- |
| Run-1 | 2026-11-10 | Knockout workflow, stage 1 (task 002, KIF11) | `results/002_knockout_gene_disruption/Run-1_2026-11-10/` (was `Run1_20261110/`) |
| Run-1 | 2026-11-10 | First-runs report and first benchmark (Xiang-2021 cohort) | [historical archive](../execution_history/before_completed_only_20261112T061830Z/benchmark/REPORT_2026-11-10_first-runs.md), [Xiang evaluation](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/README.md) |
| Run-2 | 2026-11-12 | Thirteen task reports, briefs and provenance records | `results/00N_<application>/Run-2_2026-11-12/` |
| Run-2 | 2026-11-12 | Benchmark campaign: report, coverage matrix, task ledger, protocols, scripts, reports, provenance | [historical archive](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/README.md) |
| Run-2 | 2026-11-12 | Per-task benchmark records | historical archive, `benchmark/00N_<application>/Run-2_2026-11-12/` |
| Run-3 | 2026-11-12 | Measured-label metric execution: report, comparability ledger, frozen protocol, validation | [historical archive](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/README.md) |
| Run-3 | 2026-11-12 | Per-task benchmark records | historical archive, `benchmark/00N_<application>/Run-3_2026-11-12/` |
| Run-4 | 2026-11-12 | Seven completed model benchmark packages | `results/benchmarks/00N_<Model>/Run-4_2026-11-12/` |

Run-4 identifies the active completed-only publication; Run-1 to Run-3 are the retained
evidence for everything it does not re-execute. What each run did and how they compare:
[run registry](../benchmark/BENCHMARK_RUNS.md). Per-run links for every execution:
[run_registry.json](../benchmark/run_registry.json).

## Historical archive

The archive at `execution_history/before_completed_only_20261112T061830Z/` holds the
Run-1 to Run-3 benchmark evidence: fresh inference and protocols from Run-2, the
cluster-aware metric execution from Run-3, author-score replays, the CRISPRi component
test, the pre-cleanup documents and the superseded or rejected variants.

- **What happened.** The archive was part of the repository up to commit `e4868dd` and
  was removed in commit `ff7234f`, whose message describes work on a different
  environment. The 2026-11-27 repository restructure was therefore carried out on a
  checkout without it, and the documentation from that restructure pointed here instead.
- **Restoration.** The archive was restored byte-for-byte from `e4868dd`: 283 tree
  entries (279 files and 4 symlinks), each identical to its git blob.
- **Verification.** All 269 files in the archive's own
  [inventory](../execution_history/before_completed_only_20261112T061830Z/archive_inventory.json)
  match their recorded SHA-256. The three original source handles in the active
  [provenance manifest](benchmarks/PROVENANCE.json) that point into the archive
  (`Cas9_paired_differences.csv`, `specificity.json`,
  `cas13_completion_verification.json`) resolve again and match, so all 48 entries
  verify against their sources. All 399 artifacts in the Run-2 campaign provenance
  match as well. These checks run in
  [tests/test_completed_benchmarks.py](../tests/test_completed_benchmarks.py) and
  [tests/test_run_traceability.py](../tests/test_run_traceability.py).
- **Read-only history.** Nothing in the archive is promoted into the active registry.
  Documents inside it predate the repository restructure; their manifest paths may refer
  to pre-move locations, as the archive README records.
- **Stale symlink.** Four symlinks at the archive root (`config`, `results`, `runtime`,
  `tasks`) point into the live tree, as originally recorded. `runtime` no longer resolves
  because that directory was renamed to `src/`; archived documents that refer to
  `runtime/` should be read against [src/](../src/CONTRACTS.md). The other three resolve.
- **Archived tests.** `tests/test_integrated_results.py` and
  `tests/test_publication_label_benchmarks.py` inside the archive are kept as records of
  what was run at the time. They are not part of the current validation.

## Local artifacts and reproducibility

Lightweight task reports, provenance, actual input briefs and artifact indexes are
eligible for Git tracking. Large task outputs under `artifacts/`, raw references,
indexes and local runtime assets remain ignored. Some of these files exist only in this
working copy or at the absolute source paths recorded in provenance. A fresh clone does
not contain them. In particular, first-run stage-2 outputs are absent.

Benchmark predictions, metrics, logs and original inference scripts are retained in the
locations above. Moving them does not rerun the models or establish new scientific
validation. No model installation, inference, guide generation or threshold change is
part of the reorganization or of the archive restoration.

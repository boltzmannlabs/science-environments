# CRISPR Design

Application-aware CRISPR guide-RNA design environment: request routing, multi-dimensional
candidate evaluation and requirement-aware ranking across the editing modalities —
knockout · therapeutic in-vivo · variant correction (BE/PE/HDR router) · base editing ·
prime editing · CRISPRi/a · CRISPRoff · Cas13 · diagnostics · pooled libraries — with
executed computational benchmarks and enforced evidence honesty.

## About-env

- **13 fully-specified agent tasks** in the house structure (Description → Target →
  Design Constraints → Required Execution Steps → Expected Output → Constraints →
  Important Instructions), each with an example brief that validates against the
  [requirement-brief schema](config/requirement_brief.schema.json).
- **Seven completed native-model benchmarks** in the [completed-only
  registry](benchmark/BENCHMARK_RUNS.md) — RS3 Sequence, CRISPRon, CFD2016, BE-Hive BE4,
  PRIDICT2.0, DeepPrime PE2, RFcombined — with fresh native inference rerun and verified
  identical for five of them, and scientifically material limitations attached to every
  result.
- **A complete run lineage with cross-run comparisons:** four benchmark campaigns
  (Run-1 to Run-4) are registered, each stating what changed against the run before it
  and the drawback found in it. All 13 tasks have a page that sets the published
  reference beside every run's result ([run registry](benchmark/BENCHMARK_RUNS.md)).
- **Machine-checked traceability:** every benchmark execution is linked to its task,
  configuration, run metadata and results in
  [run_registry.json](benchmark/run_registry.json), and the comparison tables are
  generated from the recorded evidence, so they cannot drift from it
  ([test_run_traceability.py](tests/test_run_traceability.py), 13/13).
- **An executed end-to-end workflow (Run-1, task 002):** 8,421 windows enumerated, 227
  coding-valid guides scored on 6 endpoints, Bowtie off-target search with CFD pair
  scoring, Lindel frameshift outcomes (regression anchor 0.798) and R2/R3 ranking.
- **Machine-checked integrity:** 10/10 package validation
  ([validate_spec.py](tests/validate_spec.py)) plus publication-integrity checks
  ([test_completed_benchmarks.py](tests/test_completed_benchmarks.py) — SHA-256 artifact
  binding, fresh-inference verification, independent metric recomputation, link
  resolution).
- **Source-verified 34-tool registry** with licenses, availability and leakage notes;
  common-lore misattributions were corrected during curation, and every number carries a
  primary source.
- **Enforced honesty discipline:** per-dimension evidence, `NOT_RUN(reason)` transparency
  and `best_design=null` without wet-lab data; off-target output is prioritization,
  never a safety claim.

**Status: Partial computational workflows and executed model benchmarks; protocol v0.1 gates remain DRAFT.** All 13 tasks have hash-bound result records (Run-2_2026-11-12), and every claim in this package is traceable to what actually ran: fresh model inference, matched held-out evaluation, author-score replay, component-only tests and explicit blockers are each labeled as such. Model benchmarks validate endpoints, not full design applications; no wet-lab validation exists. Run-4 is the active publication for seven evaluations; for five tasks the latest evidence is Run-2 or Run-3. The Run-1 to Run-3 evidence is preserved, hash-verified, in the [historical archive](execution_history/before_completed_only_20261112T061830Z/README.md) (see [evidence availability](results/HISTORY.md)).

**Default operation: agent-led execution.** Give the agent a target
gene/locus and, when known, the modality (knockout · base editing · prime editing · HDR ·
CRISPRi/a · CRISPRoff · Cas13 · diagnostics · pooled library) and priorities. The agent
routes the request (DESIGN / EVALUATE / EXPLORATORY / BENCHMARK / AUDIT), resolves the
requirement brief, enumerates guide candidates, evaluates them through a fixed
multi-dimensional battery under calibrated-then-frozen gates, and returns a traceable,
per-dimension-ranked deliverable capped at `NEEDS_EXPERIMENTAL_VALIDATION`.

**One environment, modality tasks.** The battery and gates are shared; application tasks
add required stages, hard vetoes and interpretation rules — not separate generators.
Scope gates are deliberate safety posture: pathogen-diagnostics design is review-only;
plant editing is inactive pending a species adapter; microbial design runs through its
dedicated task with bacterial models only.

**Evidence base.** Built from a 2026-11-10 three-sweep source-verified curation
(on-target nucleases · precision editing & regulation · specificity/Cas13/diagnostics/
libraries) plus a local-asset audit that recovered a prior verified CRISPR-KO stack
(crisprDesign/crisprScore installed; Lindel backend PASS; Bowtie 1.3.1 + GRCh38.p14
index + GENCODE 49) and put it back to work. Misattributions in common lore were
corrected during curation (see [research notes](../../research/CRISPR-Design/research-notes.md));
unverified items are flagged UNVERIFIED rather than silently trusted.

## Read in this order

1. [Task index](tasks/README.md) — 13 tasks with per-task executed-evidence and
   published-anchor status; start at the
   [general routing task](tasks/001_crispr_design_general.md).
2. [Environment specification](ENVIRONMENT_SPEC.md): modes, inputs, brief contract,
   battery stages, ranking, benchmarking and scope gates.
3. [Models and tools](MODELS_AND_TOOLS.md): curated registry with licenses, availability
   and leakage notes.
4. [Environment configuration](config/environment.yaml), [requirement-brief contract](config/requirement_brief.schema.json),
   [candidate contract](config/candidate.schema.json); draft gates in
   [thresholds.v0.1.draft.json](config/thresholds.v0.1.draft.json) (calibrate-then-freeze).
5. [Runtime contracts](src/CONTRACTS.md): backend map, invocation discipline,
   liveness probe.
6. [Benchmarks](benchmark/README.md): the [run registry](benchmark/BENCHMARK_RUNS.md)
   (lineage Run-1 → Run-4, Run-4 against every prior run, traceability) and one
   comparison page per task.
7. [Acceptance plan](tests/ACCEPTANCE.md) and recorded package validation
   ([validation.json](tests/validation.json)); per-task [result index](results/README.md).
8. [Research notes](../../research/CRISPR-Design/research-notes.md) and
   [references](../../research/CRISPR-Design/references.md).

## Package structure

```text
CRISPR-Design/
├── README.md
├── ENVIRONMENT_SPEC.md
├── STATUS.md
├── MODELS_AND_TOOLS.md
├── config/                         # contracts, draft gates, 13 example briefs
├── tasks/                          # index and 13 task definitions
├── src/                            # runtime contracts, backend probe, knockout implementation
├── scripts/
│   ├── README.md
│   └── benchmarks/
│       ├── build_run_comparison.py     # rebuilds the comparison tables from recorded evidence
│       └── 00N_<Model>/inference.*     # original inference recipes
├── tests/                          # package, run, benchmark and traceability validation
├── benchmark/                      # definitions, run lineage, comparison, registry
│   ├── README.md
│   ├── BENCHMARK_RUNS.md               # Run-1 → Run-4 lineage, Run-4 vs prior runs, traceability
│   ├── run_registry.json               # every execution → task, configuration, run metadata, results
│   ├── run_comparison.csv              # one row per recorded measurement, with its source file
│   ├── completed_benchmarks.{json,csv}
│   └── 00N_<task-name>/README.md       # one page per task: evaluation definition + run history
├── results/
│   ├── README.md
│   ├── HISTORY.md                      # run-name mapping and evidence availability
│   ├── 00N_<application>/
│   │   └── Run-2_2026-11-12/           # 13 task reports, provenance and actual inputs
│   ├── 002_knockout_gene_disruption/
│   │   └── Run-1_2026-11-10/           # first-run stage-1 record and input snapshots
│   └── benchmarks/
│       ├── README.md
│       ├── PROVENANCE.{json,sha256}
│       └── 00N_<Model>/
│           └── Run-4_2026-11-12/       # reports, predictions, metrics, protocol snapshots, logs
└── execution_history/              # read-only Run-1 to Run-3 benchmark evidence (restored)
    └── before_completed_only_20261112T061830Z/
```

Run names follow `Run-<number>_<YYYY-MM-DD>`. Existing campaign numbers retain their
meaning; only `Run1_20261110` was renamed to `Run-1_2026-11-10`. Raw task outputs,
reference genomes and local runtimes are ignored. Lightweight task evidence, the
benchmark artifacts and the historical archive are tracked in Git. See
[results/HISTORY.md](results/HISTORY.md) for the mapping and availability details.

## Local validation

From the environment directory (or prefix each path with `environments/CRISPR-Design/`
from the repository root):

```bash
python3 tests/validate_spec.py              # package structure, contracts, links
python3 tests/test_run_traceability.py      # registry links, archive, comparison tables
python3 tests/test_completed_benchmarks.py  # completed-evidence hashes and recomputed metrics
```

- **Package validation** (`validate_spec.py`) uses the Python standard library.
- **Run traceability** (`test_run_traceability.py`) uses the standard library. It checks
  that every execution's task, configuration, run metadata and result links resolve,
  that no run directory is unregistered, that the active executions agree with the
  completed-only ledger, that every task page carries a four-run table, that the
  historical archive and the Run-2 campaign artifacts still match their recorded
  hashes, and that the comparison tables rebuild from the recorded evidence without
  drift.
- **Benchmark integrity** (`test_completed_benchmarks.py`) also needs pandas, NumPy,
  SciPy, scikit-learn and the external source roots recorded in provenance. It
  recomputes saved metrics, checks recorded inference evidence, and verifies the 48
  provenance entries against their sources and the archived inventory.

Recorded results: [validation.json](tests/validation.json),
[run_traceability_validation.json](tests/run_traceability_validation.json),
[completed_benchmarks_validation.json](tests/completed_benchmarks_validation.json).
These tests check that evidence is linked and reproducible; they do not rerun model
inference and they are not scientific validation. First-run validation additionally
requires the local scientific runtimes, reference assets and the missing stage-2
outputs; see [the acceptance plan](tests/ACCEPTANCE.md).

## Relationship to the prior base-editing environment

`environments/crispr-base-editing-environment` (single-task ToolUniverse wrapper,
ABE/CBE design) is subsumed by task 005 (base editing) here; its 50-nt-context predictor
conventions carry over where the wrapped tools are used.

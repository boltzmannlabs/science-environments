# Status

**Lifecycle:** Runtime-started (partial adapters; first executed run 2026-11-10; first
executed benchmark 2026-11-10; completed-only benchmark registry published 2026-11-12).
**Protocol:** v0.1 (draft — no engine freeze; thresholds still calibrate-before-freeze).
**Contribution status:** awaiting issue/PR assignment per repo workflow.

## Implemented and evidenced

- **Completed-only benchmark registry (2026-11-12):** seven completed
  native-model/endpoint evaluations — RS3 Sequence held-out activity, CRISPRon v1
  external activity, CFD2016 assayed specificity, BE-Hive BE4 any-edit efficiency,
  PRIDICT2.0 grouped-OOF outcomes, DeepPrime PE2 fixed test, RFcombined published-method
  refit ([BENCHMARK_RUNS.md](benchmark/BENCHMARK_RUNS.md)). Fresh native inference was
  rerun and verified identical for RS3, BE-Hive, PRIDICT2.0, DeepPrime and CFD; CRISPRon
  and RFcombined retain their already-completed native runs. No heuristic rule,
  missing-feature imputation or surrogate endpoint was added; publication integrity is
  machine-checked ([tests/test_completed_benchmarks.py](tests/test_completed_benchmarks.py)
  → [completed_benchmarks_validation.json](tests/completed_benchmarks_validation.json)).
- **Run lineage and traceability (2026-12-04):** four benchmark campaigns are registered
  in [run_registry.json](benchmark/run_registry.json) — Run-1 (2026-11-10), Run-2,
  Run-3 and Run-4 (2026-11-12) — each with its configuration change against the prior
  run and the drawback found in it
  ([BENCHMARK_RUNS.md](benchmark/BENCHMARK_RUNS.md)). Every execution (27) is linked to
  its task, configuration, run metadata and results. All 13 tasks have a benchmark page
  comparing the published reference with every run; the tables are generated from the
  recorded evidence ([run_comparison.csv](benchmark/run_comparison.csv), 262
  measurements from 34 recorded files). Run-4 equals Run-3 on all 18 correlation rows
  and its point estimates equal Run-2's.
- **Per-task records (Run-2_2026-11-12):** all 13 tasks have result records
  (brief + provenance + REPORT) under `results/00N_<application>/`. The Run-2/Run-3
  benchmark evidence is in the [historical archive](results/HISTORY.md#historical-archive):
  the [campaign report](execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md),
  [coverage matrix](execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/modality_performance_coverage_matrix.csv)
  and per-task Run-2/Run-3 records. Evidence classes are stated per task (fresh
  component evaluation · matched model components · author-score replay ·
  component-only test · blocked endpoint).
- **Runtime phase (2026-11-10, first executed):** task-002 Run-1 executed end-to-end —
  8,421 windows enumerated, 227 coding-valid scored on **6 endpoints** (RuleSet1,
  RuleSet3-Sequence-Hsu2013, CRISPRater, CRISPRscan-T7-context, **CRISPRon**, Lindel
  frameshift); GRCh38 Bowtie-1.3.1 index rebuilt; off-target + CFD + DRAFT gates +
  R2/R3 ranking. Retained artifacts cover stage-1; the stage-2 outputs were not
  retained in the repo copy (noted in [runtime contracts](src/CONTRACTS.md)), so
  `tests/test_first_run.py` passes its stage-1 checks (coordinate integrity, Lindel
  regression anchor 0.798, cross-endpoint sanity) and fails the stage-2-dependent
  checks on file presence — regenerate by rerunning `run_002_specificity.R`.
- **CRISPRon installed & verified** (Zenodo v1.0, AGPL-3.0 internal-use; regression
  `TEST ok`; Keras-2/TF-2.14 pin documented; CRISPRoff features via RTH-tools-admin).
  New-models survey (source-verified) archived; second wave queued: Azimuth-2.0 (py2.7),
  DeepSpCas9 (py2.7/TF1, MIT subtree), **DeepCas12a (Apache-2.0, torch)**; DeepHF
  standalone repo confirmed dead (404) — registry corrected.
- **First executed benchmark (2026-11-10):** Xiang-2021 TRAP12K D10+dox clean-cohort
  evaluation — RS3 **0.516 [0.500–0.530]**, CRISPRon 0.504 [0.489–0.519] (exposed), RS1
  0.222, CRISPRater 0.091 vs **D8/D10 assay concordance 0.615 (not a predictor
  ceiling)**; blind label join; no tuning; methodology correction documented (GEO
  read-count columns ≠ editing rates) —
  [first-runs report](execution_history/before_completed_only_20261112T061830Z/benchmark/REPORT_2026-11-10_first-runs.md) and
  [Xiang-2021 evaluation](execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/README.md).
- **Curation (2026-11-10):** three-sweep source-verified tool/benchmark curation
  (on-target nucleases · precision editing & regulation · specificity/Cas13/diagnostics/
  libraries) with per-URL primary-source verification; 34-tool registry with licenses,
  availability, dataset pointers, leakage notes; misattribution corrections recorded
  (DeepSpCas9 = Sci Adv 2019 with 12,832 pairs — not "Nat Methods ~51k"; RS3 = DeWeirdt
  2022 — not "Hart 2017"; BE-Hive = Arbab 2020 Cell; DeepPE = Kim 2021 NBT; DeepBE =
  N. Kim 2024 NBT; CRISPR-BERT/CRISPR-Net are off-target tools; "MULTIPRIME",
  "CRISPR-RT", "CRISPRi-ML" unverified/nonexistent). Source workspace:
  `~/IMRAN/NOV26/cirspr-sci-env` (application map, TOOL_REGISTRY.csv, per-area tool
  docs, benchmark ledger).
- **Task taxonomy:** 13 task documents in the house structure (general routing + 12
  modality/application tasks), each with application-specific stages/vetoes/weights,
  example request briefs (illustrative-only markers), executed-evidence status and
  published-anchor status.
- **Contracts:** requirement-brief and candidate JSON schemas; environment.yaml policy;
  thresholds DRAFT v0.1 with per-threshold provenance and calibrate-before-freeze rule.
- **Local asset verification (inherited):** prior KIF11 CRISPR-KO run provides
  crisprDesign/crisprScore installed with frozen R library; Lindel backend interface
  test PASS (0.798); Bowtie 1.3.1 with checksum-verified GRCh38.p14 index; GENCODE 49;
  transcript/CDS validation pipeline; documented off-target policy v1.0.
  `src/probe_backends.py` re-checks presence on demand.
- **Package validation:** `tests/validate_spec.py` (stdlib) — files/links, task house
  structure, schema well-formedness, example-brief schema conformance, YAML invariants,
  benchmark-doc structure, results-tree conventions. See
  [tests/validation.json](tests/validation.json).
- **Historical archive (reorganized 2026-11-12; restored 2026-12-04):** 269 mixed
  benchmark files are inventoried under `execution_history/`. The archive had been
  removed from the repository in commit `ff7234f` and was restored byte-for-byte from
  the preceding commit: all 269 inventory hashes match, the three provenance source
  handles that point into it resolve, and all 399 Run-2 campaign artifacts verify.
  See [evidence availability](results/HISTORY.md#historical-archive).

## Not established

There is no wet-lab validation of any candidate; no therapeutic safety or off-target
safety claims; `best_design=null` throughout. Adapters beyond the knockout stack are not
yet built (CRISPRon/RS3/Lindel/CFD/Bowtie live; Elevation, variant-aware
CRISPRitz/CRISPRme, PRIDICT2.0, BEDICT2.0, DeepCas12a pending); gates remain DRAFT
(not calibrated, not frozen); no delivery prediction; plant and pathogen-diagnostics
execution gated. Model benchmarks validate endpoints, not design applications: weak BE4
transfer, GFP leave-screen-out CRISPRi performance, the diagnostics replay that is a
numeric author-score replay rather than inference, the blocked epigenetic endpoint and
author-score-replay-only plant/microbial evidence are all stated as limitations in the
registry and task files. Five tasks (007, 008, 010, 012, 013) have no completed
evaluation in the active registry; their latest evidence is Run-2 or Run-3. Run-1's
stage-2 workflow outputs were never retained.

## Open backlog

1. Runtime phase: backend adapters + ranking implementation (R1–R3) + explorer loop (X1–X5).
2. Threshold calibration on Kim-2019 held-out + Konstantakos 6-disjoint-set data → gate freeze v1.0.
3. Remaining benchmark arms (pre-registered plan in the
   [historical registry](execution_history/before_completed_only_20261112T061830Z/benchmark/BENCHMARK_RUNS.md)):
   CFD-vs-Elevation on CHANGE-seq; BEDICT2.0/DeepBE on BE-dataHIVE held-out editors;
   PRIDICT2.0 self-hosted CLI on Mathis held-out.
4. Bulge-aware + VCF-aware off-target layer (CRISPRitz/CRISPRme install decision;
   CC BY-NC CRISOT redistribution question).
5. PRIDICT2.0 CLI local deployment + Mathis held-out data licensing check.
6. Cas12a decision: Kim-2018 model via crisprScore vs Luo-2019 R package.
7. Diagnostics EasyDesign replay fix (nonnumeric dash tokens) before any diagnostic
   benchmark claim; epigenetic endpoint unblocking (labels + adapter).

## Repository structure update — 2026-11-27

- Benchmark definitions and evaluation limits remain in `benchmark/`; the seven
  completed execution packages and hash manifests moved to `results/benchmarks/`.
- Original inference scripts moved to `scripts/benchmarks/`. All 48 hash-bound copied
  scientific artifacts retain their original SHA-256 digests and source handles.
- Run names use `Run-<number>_<YYYY-MM-DD>`: `Run1_20261110` became
  `Run-1_2026-11-10`; existing Run-2 and Run-4 campaign identifiers are retained.
- Documentation, test defaults and backend-probe references now use `src/`.
  Lightweight task evidence is eligible for Git tracking; large local outputs,
  references and runtime assets remain ignored.
- Technical validation after the archive restoration: package checks 10/10, benchmark
  integrity 6/6 (source-copy verification and archive preservation now pass), run
  traceability 13/13; see [benchmark results](tests/completed_benchmarks_validation.json)
  and [traceability results](tests/run_traceability_validation.json).
- First-run stage-2 outputs remain absent. See
  [evidence availability](results/HISTORY.md). No scientific workflow was rerun.
- Work remains on the existing `imran/crispr-design` task branch. Issue assignment,
  commit, PR, manual review and merge remain pending under the contribution workflow.

- Benchmark directories now follow task filenames (`00N_<task-name>/`); eight task
  indexes reference the seven shared evaluations. Execution records and hashes retain
  their existing model identifiers.
- 2026-12-04: the historical archive was restored and the run lineage, the per-task
  comparison pages, the traceability registry and their tests were added. No model was
  run, no gate or threshold changed, and no number in the completed-only registry
  changed.

- 2026-12-15: validation harness v0.2 shipped (`scoring/`): per-modality fidelity packs (base editing / prime editing / regulation / Cas13), flag-unless-brief-veto gate semantics codified from the draft config, brief-integrity checking (--config; D8 disqualifier + A7), variant-aware RNA sequence matching, genome-stub guards. All 10 paper-task validation runs re-scored; evaluations regenerated as four-stage `evaluation.json` per run.

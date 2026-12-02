# Task 22: specialist run run_001_specialist_20261130

**Task:** `task_022_abbind_antibody_binding_ddg_prediction`. **Scientific state:** `completed_archived_prediction_assessment`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: original candidate table. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

HER2-only correlations computed from archived predictions cannot be compared as wins to whole-AB-Bind paper aggregates. No fresh model-inference improvement.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261129_110313_ec9fc3`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Task 022 — HER2/Trastuzumab AB-Bind ΔΔG assessment (run_001_subagent_20261129T105945Z)

## Scope performed
Scored the exact 38 `#PDB=1N8Z` records from the pinned AB-Bind source (sarahsirin/AB-Bind-Database @ f5af13df80000ad9e438a6ccf1147bd5f9d55dba; CSV sha256 078ab9b5…), including both repeated mutation strings (`H:Y100aF`, `L:H91F`) and four multi-substitution records (AB1N8Z_0322–0325). All mutations are in the antibody H/L chains; antigen chain C was left unedited. Parent-relative ΔΔG uses the AB-Bind prepared 1N8Z Fab structure (chains H/L/C, C_HL mapping). No sequence redesign was performed.

## Method provenance (archived scores, not fresh inference)
The saved specialist hierarchy returned five genuine leaf research records (native IDs sa-0-07d6fa13, sa-0-cff194bb, sa-0-6d78e85c, sa-0-efa8f1e7, sa-0-d1d59327; coordinator sa-0-dcb884cd; lead sa-0-df23e1e4). The reviewed portfolio proposed GearBind and Stability-Binding DDG first. MAIN verified: the Boltzmann `stability-binding-ddg` wrapper randomizes residues at supplied positions and cannot score the exact 38 specified substitutions; GearBind weights were downloaded but its required FoldX mutant structures could not be generated because the locally available FoldX 5.1 binary's license expired 2025-12-31. Therefore MAIN executed the task's documented archived-prediction route using the authoritative AB-Bind repository's `ABbind_compt_data.zip` (sha256 0a9e71bfe6…). FoldX and STATIUM scores cover all 38 rows (36/37 unique constructs, joined to repeated rows); Rosetta and Discovery Studio cover 32 rows each and are reported with partial coverage, never imputed. Score direction is positive = weakened binding; no sign flip, calibration, fit or transformation was applied. Predictions were frozen (raw/prediction_freeze.json) before evaluator labels were joined.

## Calculated findings (actual numbers; frozen protocol)
Primary Pearson r / Spearman ρ / conditional ROC-AUC on matched 1N8Z rows:

| Method | n | Pearson r (95% CI) | Spearman ρ | ROC-AUC (improved/weakened) |
| --- | ---: | --- | ---: | --- |
| FoldX | 38 | 0.379 [0.067,0.623] | 0.375 | 0.687 (11/27) |
| STATIUM | 38 | -0.030 [-0.347,0.292] | -0.017 | 0.500 (11/27) |
| Rosetta | 32 | -0.007 | 0.258 | 0.575 |
| Discovery Studio | 32 | 0.509 | 0.486 | 0.680 |

Dedup sensitivity (one representative per unique mutation string, lowest source_data_row): FoldX r=0.381, Discovery Studio r=0.504; secondary only.

EP04 (strict |ΔΔG|>1 kcal/mol HER2 subset) is **UNDEFINED** for every method: 0 improved-binding examples and 12 weakened examples (9 for partial-coverage methods). No 0, 0.5, relaxed filter or copied paper AUC was substituted.

The paper-reported FoldX r=0.34 and AUC 0.81/0.87/0.88 are whole-AB-Bind aggregates, not 1N8Z baselines; they are recorded separately in benchmark_comparison.csv. The observed 1N8Z-only correlations (FoldX 0.379, Discovery Studio 0.509) are new calculated values, not benchmark wins over the paper.

## Controls and limitations
- Label exposure: terminal inspection displayed ddG values from a non-pinned local 34-row CSV before freezing; disclosure in `src/task_022_abbind_antibody_binding_ddg_prediction/run_001_subagent_20261129T105945Z/inputs/label_exposure.md`. No per-variant labels entered any scoring or research context; strict MAIN blinding cannot be claimed. No signs, transforms, eligible rows or model winners were chosen from the exposed values; all choices were frozen before the evaluator join.
- Numbering: insertion-code case normalized `100a→100A` per reviewer finding EV2-006; shifted heavy-site count corrected to 8/14 per EV2-005; all 48 substitutions across 38 records verified in the antibody chains.
- Raw prediction files contain no outcome columns (verified). Evaluator labels were joined only in raw/evaluation_table.csv.
- Archived scores are not newly executed model inference; no calibrated units beyond the source's published ΔΔG-like scores are asserted.
- No DockQ/enrichment/expression/ELISA/DMS endpoint was computed; those are out of scope.

## Artifacts
`run.json`, `candidates.csv`, `shortlist.csv` (20 lowest predicted-ΔΔG rows from frozen FoldX scores), `sequences.fasta` (parent H/L), `metrics.csv`, `benchmark_comparison.csv`, `raw/` (panel manifest, frozen predictions, evaluation table, metrics, sensitivity), `structures/` (source parent PDB copy). Benchmark comparison and figures: `benchmark/.../task_022…/comparison.md` and `figures/`.


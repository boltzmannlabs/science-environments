# Task 19: specialist run run_001_specialist_20261130

**Task:** `task_019_abbibench_antibody_affinity_ranking`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: original candidate table. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

All three same-method assay-specific correlations fall below their source rows: ProteinMPNN0.10248<0.13; ESM-IF1 0.12126<0.13; AntiFold0.17513<0.18.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261129_110247_80cea0`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Task19 — Angiopoietin-2 / 5A12 binding-enrichment ranking (run_001_subagent_20261129T105945Z)

## Performed methods

Assayed the released AbBiBench `5a12_ang2` panel (Ang2 / 5A12) with three frozen,
structure-conditioned inverse-folding scores and compared their ranking with the
held-out source log-enrichment labels. The 5A12 VEGF assay was not scored or mixed
into any comparison.

Panel: dataset `AbBibench/Antibody_Binding_Benchmark_Dataset`, revision
`faf24605f72dbc9e76c3c4cbf3f944e94394a1c3`; actual downloaded rows 944 =
1 WT control + 943 mutants (796 heavy-only, 104 light-only on a common
2-substitution heavy background, 43 paired), reconciling the manuscript's
943-variant count. Template 4ZFG (`4zfg_hla.pdb`, chain order H/L/A, antigen A):
chain L equals the panel parent light 213/213; chain H differs from the panel WT
heavy only at residues 53 (P→L) and 57 (Y→C). This constant offset was validated
on all 944 rows with zero exclusions. Full paired VH/VL sequences were built using
WT fill-in on the unmutated chain; no variant sequence was edited.

Frozen methods (pinned AbBiBench code at `85645eaa94418034ee6ef6e21666b683c142fa02`):
1. ProteinMPNN dual-chain complex log-likelihood, weights `v_48_020.pt`, wrapper
   seed 42 / MPNN seed 37, higher = stronger.
2. ESM-IF1 complex-wide GVP inverse-folding log-likelihood, official Meta weights
   SHA-256 `be4ba36edec22a9bfaa4946ff6b2815f1f19d8a3d7e0eada8b796d5a0eae9fd4`.
3. AntiFold antibody-tuned complex-wide log-likelihood, official weights SHA-256
   `d5c442fa0372c28f4d0026d2f551b6f8ba7e7a127cb6837813a88093ed233e9e`.

All three score definitions, direction, eligible population and the top-20 rule
(score descending, lexicographic candidate-ID tie-break, WT excluded) were frozen
in `inputs/scoring_protocol_FROZEN.json` at 2026-11-29T11:29Z. Bounded 4-row
pilots of all three succeeded before full-panel launches. Narrow compatibility
shims (verified checkpoint hash before `weights_only=False`, and the biotite
`filter_backbone`→`filter_peptide_backbone` rename) were recorded prospectively in
`inputs/EXECUTION_COMPAT_NOTE.md`; no scoring logic changed. Full panels were scored
at 944/944 finite scores per method under the shared GPU lock, one GPU stage at a
time. Scores and three deterministic top-20 lists were frozen at
2026-11-29T12:49:41Z (`raw/frozen_scores_and_shortlists.json`, SHA-256
`5bde8e7ff2324caee590c7b5e358877df1b5838392020b3ecc42c8713d340b5d`) BEFORE any
label join. Held-out log enrichment was then joined once, as-is (no second log,
no sign flip), by unique `candidate_id`.

## Calculated findings

Spearman ρ over all 943 eligible matched mutants (WT control excluded):

| Method | Computed ρ | Bootstrap 95% CI (1000 resamples, seed 20261129) | Source-reported Fig 3a ρ | n |
| --- | ---: | --- | ---: | ---: |
| ProteinMPNN | 0.1025 | 0.0355 – 0.1703 | 0.13 | 943 |
| ESM-IF1 | 0.1213 | 0.0527 – 0.1873 | 0.13 | 943 |
| AntiFold | 0.1751 | 0.1039 – 0.2351 | 0.18 | 943 |

The common matched population across all three models is 943 candidates; the
per-model ρ values on that common set are identical to the full eligible-set
values above. All three computed values are positive and of similar magnitude to
the source-reported assay-specific values; AntiFold ranks highest in this panel.
These are independently computed values on this downloaded revision, not exact
reproductions of the published numbers; the source values are recorded as
`source_reported` and are conditionally comparable, not thresholds.

Coverage per model: scheduled 944, scored 944 (finite), failed 0, matched 943,
WT control excluded 1, unmatched 0. No score was imputed or silently dropped.

Deterministic top-20 shortlists (frozen before labels) are in `shortlist.csv`;
the WT control does not appear in any shortlist. Complete per-candidate scores
and statuses are in `candidates.csv`; sequence records in `sequences.fasta`;
numeric metrics in `metrics.csv`; scoped comparison in `benchmark_comparison.csv`.

## Comparison scope and interpretation

- Endpoint: Spearman ρ of frozen computational score vs source log enrichment,
  within `5a12_ang2` only. Higher log enrichment denotes stronger enrichment.
- Direct-Kd fivefold Precision@k is NOT applicable to this enrichment assay and
  remains explicitly undefined (not zero).
- The WT parent control was scored but excluded from mutant correlations and all
  shortlists; its own score/label are retained in `raw/evaluation_full.json`.
- No model ranking, calibrated affinity or experimental outcome is inferred beyond
  the ranking correlation measured here.

## Label-isolation disclosure

MAIN inspected a few raw `binding_score` values and aggregate statistics during
initial inventory (2026-11-29T11:05Z); see
`src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129T105945Z/inputs/LABEL_EXPOSURE_NOTE.md`.
Strict end-to-end blinding is therefore NOT claimed. From the panel freeze at
11:07Z onward all research workers, score definitions, scoring jobs and the
top-20 selection used the unlabeled panel only; the quarantined label table was
joined exactly once, after scores and shortlists were frozen. No sign, transform,
eligible row or model winner was chosen from held-out outcomes.

## Supporting artifacts

- `run.json` — configuration, identities, hashes, stages, outcome.
- `candidates.csv`, `shortlist.csv`, `sequences.fasta`, `metrics.csv`, `benchmark_comparison.csv`.
- `raw/scores_*.csv` — native per-row score outputs (944 rows each).
- `raw/frozen_scores_and_shortlists.json` — pre-label frozen scores and top-20.
- `raw/evaluation_full.json` — post-freeze label join, bootstrap CI and coverage.
- Source methods and logs: `src/.../workflow.md`, `src/.../logs/`.


# Task 6: specialist run run_001_specialist_20261130

**Task:** `task_006_vhh_ha_rsv_fixed_framework_design`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved selected/evaluated panel only; complete source pools remain in raw artifacts where retained. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

Matched 3EAK scaffold control and BioPhi convention. This is a sequence descriptor; no published population or affinity superiority.

Numerical example: **OASis Identity**, matched reference **0.6134453781512605** → candidate **0.7142857142857143 0-1**, `antibmpnn_10`; higher is preferred. This is a matched antibody/control comparison, not a base-agent ablation or a published-benchmark superiority result.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261125_050335_76f8db`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Report — task_006_vhh_ha_rsv_fixed_framework_design

**Run:** `run_001_ppiflow_antibmpnn_boltz2` · **Format:** `antibody_design_bundle` ·
**Status (scientific):** completed with declared limitations below. This is a
computational reproduction of the task's four requested properties; it is not
experimental validation and does not reproduce the published population
summaries or the RF2/AF3 joint structure filters.

## 1. Inputs and preparation (reused, not repeated)

- Scaffold: 3EAK chain A residues 1–127, 95/95 framework residues outside the
  task CDR spans (one-based 26–35 / 55–60 / 102–117). Hash and maps in
  `shared/prep/` and `evaluation/candidates/candidate_table.json`.
- HA antigen: 5VLI chains A+B (HA2 stem; hotspots B521/B545/B552), binder/waters/
  glycans removed. RSV antigen: 7LUC chains A+B+C (site III anchors A305/B456),
  six Fabs removed, no 250–380 crop. Preparation hashes in
  `shared/prep/prep_declarations.json`.
- Generation artifacts from the accepted prior session were reused without
  re-running any model: PPIFlow codesign (HA 10, RSV-A305 10; the separate
  RSV-B456 cell failed at inference and its native log is retained), and an
  accepted AntiBMPNN platform job (16 sequences, seed 37, temperature 0.1).
  CDR3 lengths among PPIFlow candidates span 5–13 as requested.

## 2. Validity and assessment construction

37 candidates: 20 PPIFlow + 16 AntiBMPNN + 1 parent control. All 36 designs pass
the CDR-only edit / framework-identity check; no exclusions. Canonical VHH
structures are kept separate from assessment complexes. Assessment complexes
for AntiBMPNN are backbone-only CDR models on the retained parent pose —
sequence-only redesign does not provide side-chain coordinates, and full-side-
chain threading from a different residue identity produced chemically invalid
atom names (documented in `evaluation/rebuild_antibmpnn_structures.py`). Cross-
target decoy complexes were built by the declared framework-Cα superposition
protocol; canonical files were never modified.

## 3. Methods actually executed

| Property | Tool / definition | Scope |
| --- | --- | --- |
| Aggregation | Aggrescan3D 2.0 standalone folded-state per-residue SAP mean (native A3D scale, lower better). Secondary: Kyte–Doolittle mean over Shrake–Rupley relative SASA > 0.3; sequence-only KD mean kept distinct. No cross-method cutoff. | 37/37 candidates + parent; native A3D CSVs in `evaluation/native/aggrescan3d/`. |
| Humanness | BioPhi 1.0.11 OASis Identity, Kabat numbering, relaxed peptide prevalence ≥10% of subjects against OASis_9mers_v1.db (552,687,366 peptide rows, 231 subjects, gzip md5 `28fa18135b3ef1710970f72b5953cbc5`). Higher = more human-like. | 37/37; full XLSX with per-position sheets in `evaluation/native/humanness/oasis_full.xlsx`. |
| Interface energy | PRODIGY 2.2.4 (`prodigy_prot`, struct-filter env), predicted binding affinity in kcal/mol, partner selection A/B (HA) or A/T (RSV), more negative = favorable, identical protocol across panel. | 108 scored complexes (54 on-target + 54 decoy); native stdout/stderr in `evaluation/native/prodigy/`. |
| Specificity | Two-point contrast D = ΔG(decoy) − ΔG(intended), kcal/mol; positive favors intended. HA campaign decoy = RSV 7LUC; RSV campaign decoy = HA 5VLI. | Minimum panel both directions; no-contact decoys (8) recorded as undefined, never zero. |

The OASis branch was left "pending" in the research portfolio but the database
later completed download with the exact expected checksum; the executed
humanness measure is the published OASis definition, not the reference's older
whole-VHH 9-mer presence fraction (0.5487), which is a different scale and is
not numerically graded here.

## 4. Results (per-campaign; pooled summaries kept separate)

Parent control: SAP −0.5044 (A3D scale), exposure-filtered KD −0.2168,
OASis Identity 0.6134, PRODIGY ΔG −17.1 kcal/mol (HA) and −15.9 kcal/mol (RSV).

| Campaign | n | SAP mean (range) | OASis Identity mean (range) | On-target ΔG mean, kcal/mol (range) | Specificity D mean, kcal/mol (measured n) |
| --- | ---: | --- | --- | --- | --- |
| HA | 26 | −0.393 (−0.584 … −0.208) | 0.6663 (0.6283 … 0.7143) | −12.55 (−18.9 … −5.0) | −3.82 (n=23) |
| RSV | 26 | −0.395 (−0.584 … −0.210) | 0.6668 (0.6283 … 0.7143) | −12.33 (−16.1 … −6.0) | −7.80 (n=21) |

Individual observations and every native artifact path are in
`bundle/property_predictions.csv`, `bundle/specificity_predictions.csv`, and
`bundle/metrics.json`. Eight decoy complexes had no PRODIGY contacts; these are
retained as valid negative observations with undefined D.

## 5. Selection (predeclared rule, frozen before inspection)

`evaluation/selection_rule.json` (declared 2026-11-25T07:25Z) ranks each campaign
separately by equal-weight mean within-panel percentile rank on four properties
(SAP lower better, OASis Identity higher better, interface ΔG more negative
better, specificity D higher better; no-contact decoys get best specificity rank
with an explicit flag). Top five per campaign:

- HA: antibmpnn_11, antibmpnn_15, antibmpnn_10, antibmpnn_13, antibmpnn_12.
- RSV: antibmpnn_14, antibmpnn_12, antibmpnn_08, antibmpnn_10, antibmpnn_02.

These are computational shortlists only; no binding affinity is calibrated and
no experimental outcome is claimed.

## 6. Scope and limitations

1. PPIFlow RSV conditioning used one protomer per run; the interprotomer face is
   approximated by the union of two single-chain families.
2. AntiBMPNN assessment models are backbone-only at CDR positions.
3. PRODIGY contact-based affinity is not Rosetta ddG; cross-method thresholds
   are not assigned. Published SAP/OASis/Rosetta-ddG population summaries and
   the RF2/AF3 joint filters were not reproduced.
4. The published RSV crop (250–380) does not contain both site-III anchors; this
   run used the full prepared 7LUC trimer as the task requires.
5. No positive control failed; the parent was successfully measured in both
   panels. The RSV-B generation cell is a retained negative execution result.

## 7. Artifact index

`bundle/` (five required deliverables) · `evaluation/candidates/` (candidate
table, sequence FASTA, complex manifest) · `evaluation/structures/` (canonical
and assessment PDBs) · `evaluation/native/` (raw Aggrescan3D CSVs, BioPhi XLSX,
PRODIGY stdout/stderr) · `evaluation/selection_rule.json` · `code/` and `logs/`
(the generation and evaluation drivers and their execution logs).


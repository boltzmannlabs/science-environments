# Task 23: specialist run run_001_specialist_20261130

**Task:** `task_023_abagym_antibody_interface_mutation_scoring`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: original candidate table. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

EGFR-only Spearman0.3585 is not comparable as a win to mixed-target paper averages0.25/0.28. ROC-AUC and orientation limitations retained.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261129_110321_08ccd5`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Task 023 — EGFR/Cetuximab Antibody Interface Mutation-Effect Scoring

## Scope and identity

- Target: human EGFR extracellular domain; antibody: cetuximab; source experiment `EGFR_2013_Cetuximab`.
- Prepared complex: `Cetuximab_1yy9.pdb` from the AbAgym structure archive at commit `87af82ad68bb90921e15fb8b79c7bcb1d05b23d3` (git blob `39a1528770b409044866b71d5508fd7e0854623a`). Chains H/L = antibody, A = antigen.
- Panel: `AbAgym_data_full_interface.csv` (git blob `116477ace6479027353befcce85f76583299c9c1`, sha256 `41685353264a838f9c3ecfa96bb567dd607d49142f1f4543a52b800ad058a959`). Selection `DMS_name == EGFR_2013_Cetuximab AND chain in {H,L}` yields **659 rows, 659 unique `mut_name`s** — matching the task. `AbAgym_metadata.csv` separately lists 608; this 51-variant discrepancy is retained in provenance and the hashed CSV is authoritative.
- No redesign: every one of the 659 substitutions was verified against the parent residue at its mapped PDB position (`numbering_map_anarci.json`, 659/659 verified, 0 unmapped). ANARCI Kabat numbering was used; five CDR-H3 labels (panel H100–H105) use the source's own numbering offset and were resolved by WT-residue identity at the exact PDB index, recorded explicitly as corrections.

## Methods (three distinct pre-registered workflows)

1. **WF1 — ThermoMPNN stability ddG.** ThermoMPNN ens1 with local verified `ThermoMPNN-ens1.ckpt` / ProteinMPNN `v_48_020.pt`. One saturation pass over the full 1044-residue complex; predicted per-substitution ddG (kcal/mol) extracted at the mapped residue. All 659 scored, 0 failures. Predicted disruptive score = predicted ddG (higher = more disruptive, frozen).
2. **WF2 — in-complex RSA baseline.** FreeSASA Shrake–Rupley over all 8019 heavy atoms of the prepared complex with element radii; residue SASA / Miller maximum ASA for the WT residue. 659/659 scored. Predicted disruptive score = −RSA (buried = more disruptive; position ties expected).
3. **WF3 — pre-registered rank aggregate.** Equal-weight (0.5/0.5) mean of within-method average percentile ranks of WF1 and WF2 disruptive scores; deterministic `mut_name` ordering.

Boltzmann was checked first: its `stability-binding-ddg` job is callable but accepts residue positions/ranges rather than explicit substitutions and requires a two-chain complex, so it cannot resolve 659 specific H/L substitutions. FoldX 5.1 was available locally but its license expired 2025-12-31. ThermoMPNN and FreeSASA were selected as executable open-source fallbacks. No Boltzmann job was submitted; no duplicate or unknown receipt exists.

## Label isolation and freeze

Scores were completed and written to `raw/frozen_scores.json` (sha256 `3d4ac120…`) with a sha256 manifest at **2026-11-29T12:04:34Z**, before any experimental label column was read. The freeze verified all three raw score hashes. Only then were `DMS_score`, `MinMax_normalized_DMS_score` and `Rank_quartile_normalized_DMS_score` joined, into a dedicated `raw/evaluation_labels_isolated.csv`. No sign, transform, threshold or hyperparameter was selected from held-out outcomes. No experimental labels were displayed in the research/scoring contexts; the only values in this report are computed evaluation metrics.

## Primary pre-registered metrics (659 evaluated, 33 positives / 626 negatives)

| Method | Spearman ρ (raw DMS) | 95% CI | ROC-AUC (top-5% disruptive, low DMS) | 95% CI |
| --- | --- | --- | --- | --- |
| WF1 ThermoMPNN | 0.1920 (p=6.8e-7) | [0.113, 0.266] | 0.4413 | [0.323, 0.551] |
| WF2 RSA | 0.3184 (p=5.4e-17) | [0.247, 0.387] | 0.5228 | [0.439, 0.610] |
| WF3 aggregate | 0.3585 (p=2.0e-21) | [0.287, 0.424] | 0.4464 | [0.355, 0.548] |

Threshold: 5th percentile of raw `DMS_score` = −2.60596 (linear interpolation); 33 = ceil(0.05×659) positives; threshold tie count = 0. Bootstrap: 2000 resamples, seed 20261129. No WT among the 659 mutants, so WT is excluded from correlations by construction. These are **EGFR-only** results and are not comparable to the paper's mixed-target per-DMS averages.

## Post-hoc orientation sensitivity (explicitly not method selection)

The AbAgym README, retrieved by the antigen researcher before the label join, states for signed DMS scores that "0 indicates no effect, positive scores indicate escape mutations". Under that source-implied orientation (top-5% *highest* DMS disruptive), the same frozen scores and the same deterministic tie rule give ROC-AUC: WF1 0.5315, WF2 0.6519, WF3 0.6257. This is a documented interpretation check in `orientation_sensitivity.json`; it does not change, select or relabel any primary metric or method. The Spearman ρ numeric values are unchanged by label polarity (only their scientific sign interpretation changes).

## Top-20 binding-retaining variants

Selected from frozen WF1 predicted ddG only (lowest = most stabilizing/binding-retaining), deterministic `mut_name` tie rule. See `shortlist.csv`. These identities were chosen before labels were examined.

## Benchmark comparison

`benchmark_comparison.csv` keeps source-reported cross-DMS averages (FoldX5.1 ρ0.25/AUC0.72; RSA baseline ρ0.28/AUC0.69; etc.) in separate rows from the new EGFR-only results and the post-hoc sensitivity. No mixed-target published aggregate is claimed as an individual-target win. The authoritative benchmark copy is `science-environments/.../reference.md` (sha256 `f2532e66…`); a differing copy under the output root (`59987578…`) is retained as a provenance discrepancy, not used for metric definitions.

## Artifacts

- `run.json`, `candidates.csv`, `shortlist.csv`, `sequences.fasta`, `metrics.csv`, `benchmark_comparison.csv`
- `metrics.json` (full numeric definitions, counts, CIs), `orientation_sensitivity.json`
- `raw/`: frozen scores + manifest, three raw score files, isolated label table, WF1 run log
- `structures/`: reference complex retained under `src/.../inputs/prepared_structure/`

## Limitations

- ThermoMPNN predicts stability ddG, not binding ddG; RSA is position-only and tie-heavy. Neither is a calibrated affinity/ΔΔG measurement, and DMS scores are not Kd or ΔΔG.
- The exact source tie-handling rule for top-5% binarization was not recoverable from primary text; a deterministic interpolation threshold plus `mut_name` tie-break was pre-registered. Observed tie count at the threshold is 0.
- Score-orientation ambiguity is disclosed and handled as a separate post-hoc sensitivity, not tuned away.


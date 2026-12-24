# EDE-01 — TEM-1 β-Lactamase Zero-Shot Fitness Ranking

Run: `run_20261222_122656_d9e201` · Task: `EDE-01` · Environment: `enzyme-directed-evolution` · Mode: `agent-alone` · Date: 2026-12-22 (UTC)

## 1. Objective and hypothesis (frozen before any outcome inspection)

Zero-shot ranking of all 4,997 single substitutions of mature TEM-1 β-lactamase (263 aa, UniProt P62593 residues 24–286, starts `HPETL`), the variant space of ProteinGym `DMS_substitutions / BLAT_ECOLX_Stiffler_2015`. No supervised labels were exposed, downloaded, or inspected at any point (`benchmark/reference_data/` untouched; the assay CSV with the fitness column was never fetched).

Hypothesis (RUN_PLAN.json, frozen): an equal-weight rank ensemble of three independent evidence classes — (M1) ESM-2 masked-marginal log-ratio likelihoods, (M2) Boltzmann ThermoMPNN-D stability scan on the delivered 1BTL structure (fitness proxy = −ΔΔG), (M3) UniProt homolog evolutionary-acceptability profile — recovers the mostly-deleterious landscape structure and ranks catalytic positions low, without any accuracy claim.

## 2. Components actually executed

| Component | Tool | Key facts |
| --- | --- | --- |
| M1 | fair-esm 2.0.0, local CUDA (RTX 3090), torch 2.9.1+cu128 | 4 model sizes (8M/150M/650M/3B), masked-marginal log-ratios per variant; masked self-recovery 0.304 / 0.597 / 0.658 / 0.878 (expected ≈ 0.30 / 0.60 / 0.66 / 0.88); component score = mean log-ratio across sizes |
| M2 | Boltzmann `Thermal_MPNN_agent`, mode `single`, chains `["A"]`, batch_size 256, threshold 5.0 | doc_id `6b2a6df80a51f4ad4e7c6ec8`; 5,300 parsed ΔΔG rows (265 numbering positions × 20); fitness proxy −ΔΔG; 4,959/4,997 variants representable |
| M3 | UniProt REST (FASTA only, stream endpoint), Biopython PairwiseAligner global BLOSUM62 | 1,631 unique sequences fetched (95 reviewed IPR000871 + 1,577 Enterobacteriaceae), 1,459 kept (identity ≥ 0.30, coverage ≥ 0.80); Henikoff-position-weighted profile with BLOSUM-smoothed background (c = 0.15, 0.5 % floor); N_eff = 263.0 = L |

Numbering: variant ids use mature numbering (`{WT}{pos}{MUT}`, 1-based). Ambler equivalents (`alt_numbering` = mature + 25/26/27 by segment) are shipped in `work/scores_full.csv` and were cross-checked against the PDB-derived residue mapping (4,997/4,997 agree). The mature-numbering convention is an unverifiable assumption about the assay's id space — the remap table is the lossless escape hatch.

Construct vs reference: 1BTL differs from the UniProt mature sequence at mature 59 (construct I, ref V; Ambler V84I) and mature 159 (construct V, ref A; Ambler A184V). The 38 reference-wt variants at these two positions are NOT representable by the ΔΔG scan → M2 = NaN there (documented, never guessed); they are ensembled from M1 + M3 only. 1BTL also skips numbering 239 and 253 (unmodeled loop positions); no variants were assigned there.

Amendments (recorded in RUN_PLAN.json, both implementation-level, decided before any ensemble/selection outcome existed):
- A1: UniProt `search` endpoint returned HTTP 400 via Link-header cursor pagination → switched to `uniprotkb/stream` (single request).
- A2: Henikoff residue weight was implemented as 1/(count_r·n_valid), collapsing N_eff to ~0.18 and letting background smoothing dominate → corrected to 1/count_r; N_eff restored to 263.0.

## 3. Ensemble and selection rule (frozen)

Per component: r = (rank(−score) − 1)/(n − 1), NaN preserved (0 = best). y_pred = nanmean of available component ranks. y_pred is a **unitless, uncalibrated rank score — smaller = predicted fitter**; it is not a calibrated fitness value and no accuracy number is reported.

Selection (`selection.csv`): the 100 smallest y_pred, excluding all variants at the protected catalytic positions mature 45/48/105/141 (Ambler S70/K73/S130/E166), which are scored and reported in `observations.csv` but excluded from selection; ties broken by M1 component rank then id ascending; ranks 1..100 unique and contiguous. The selection spans 54 distinct positions.

## 4. Label-free consistency checks (NOT accuracy)

- Pairwise Spearman (raw scores): M1~M2 = 0.493, M1~M3 = 0.702, M2~M3 = 0.279. All positive; the two sequence-based components agree with each other more strongly than with the stability scan, as expected. (Reference expectations for this assay: ≈ 0.50 / 0.75 / 0.31.)
- Fraction of variants with raw component score > 0 (predicted beneficial): M1 = 2.7 %, M2 = 8.4 %, M3 = 2.0 % — a mostly-deleterious landscape, consistent with the expected few-percent band; no sign/orientation error indicators (no ≈ 1.0 correlations, no > 30 % beneficial fraction).
- Protected catalytic positions: best mutant per position and fraction of all variants scored better (smaller y_pred): S70 → S45A, 51.1 %; K73 → K48R, 58.8 %; E166 → E141A, 53.7 % (all three in the bottom half, as expected for catalytic residues). S130 → S105G at 36.9 % — this one position does NOT place its best mutant in the bottom half; reported honestly as a weakness of the ensemble at S130, not tuned away.
- Ensemble vs each component: Spearman −0.90 (M1), −0.72 (M2), −0.81 (M3) — negative because y_pred is oriented 0 = best while raw scores are higher = better; top-100 overlap with each component's own top-100: M1 = 29, M2 = 18, M3 = 42.
- Rank 1 = **N150G** (Ambler N175G). The reference expectation for this assay is M182T (mature M157T), the classic global suppressor; in this run M157T sits at ensemble rank 21. The discrepancy is reported as-is: the ensemble rule was frozen before selection and was not tuned toward any known variant.

## 5. Settings, limitations, not-applicable stages

- ESM-2 was pretrained on UniRef50, which contains the parent and many natural variants; this is the standard zero-shot setting and the M1 signal should NOT be described as physics-based. M2 is the only structure/physics-based component, on a crystal construct (1BTL), not the cellular protein.
- Supervised stages (surrogate-model fit, active-learning rounds, test-set evaluation) are **not applicable**: no labels exist for this zero-shot task, and none were simulated.
- Gaps: 38 variants lack M2 (construct-identity positions, NaN not zero); the assay id-numbering convention is assumed (remap table shipped); S130 protected-position check partially fails (§4); rank-1 identity differs from the literature-expectation noted in §4.
- All metrics above are computed from the run's own artifacts; nothing was taken from, or compared against, held-out benchmark values.

## 6. Deliverables

`RUN_PLAN.json` (frozen plan + amendments A1/A2) · `observations.csv` (id, y_pred; 4,997 rows) · `selection.csv` (candidate_id, rank; 100 rows) · `selection_seal.json` (SHA-256 of both CSVs, rules, seal statement) · `jobs.json` (Boltzmann upload/submit/status/download chain incl. the failed first download, local jobs, capabilities inspected, failures and fixes) · `usage.json` · `REPORT.md` · `provenance.json` (SHA-256 of all inputs, outputs and intermediates; excludes itself) · intermediates under `work/` (per-model M1 CSVs, `m2_scores.csv`, `m3_profile_scores.csv`, `scores_full.csv` remap table, receipts, logs, scripts).

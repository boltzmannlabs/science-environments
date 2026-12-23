# EDE-18 — Cross-Enzyme Uncertainty Calibration & EnzymeML Standardization (agent-alone)

## Summary
Completed the in-silico zero-shot calibration workflow for four ProteinGym-style enzyme assays using only public parent sequences and structures. No labeled DMS training data was provided, so no supervised calibration, 5-fold CV, or empirical uncertainty is possible. Selection is a ranked list of top-20 zero-shot proxy candidates per enzyme with structural (not empirical) uncertainty. Full EnzymeML-style JSON export.

## Inputs (all public, in ./inputs/)
- BLAT_ECOLX_Stiffler_2015 / TEM-1: 1BTL.pdb (263 aa) + P62593.fasta; UniProt P62593
- AMIE_PSEAE_Wrenbeck_2017 / AmiE: 2UXY.pdb (341 aa) + P11436.fasta; UniProt P11436
- DYR_ECOLI_Thompson_2020 / DHFR: 1RX2.pdb (159 aa) + P0ABQ4.fasta; UniProt P0ABQ4
- LGK_LIPST_Klesmith_2015 / LGK: 4ZFV.pdb (447 aa) + B3VI55.fasta; UniProt B3VI55

All fetched inputs are SHA-256-verified in inputs/fetched_inputs_receipt.json.

## Methodology (frozen in RUN_PLAN.json before any scoring)
- Stage 1 — data: 4 parent sequences, parent-PDB chain identity, no external labels.
- Stage 2 — zero-shot baseline: additive proxy scoring across 5 scoring functions per substitution: BLOSUM62, Grantham distance (inverted), Kyte-Doolittle hydrophobicity delta (abs), charge delta (abs), glycine-introduction penalty (abs). Each function z-scored per enzyme; ensemble mean across six signed z-scores; ensemble spread = std. Ranked per enzyme: ensemble_mean descending, tie by candidate_id ascending; top 20 per enzyme.
- Stage 3/4 — supervised surrogate and active-learning oracle loops: NOT POSSIBLE. No labeled training data is provided, and no fitness oracle is available. Recorded as MISSING (not zero) in provenance.json.
- Stage 5 — selection: 80 candidates (20 per enzyme), sealed by selection_seal.json; observations.csv contains all 22,990 scored single-substitution candidates with ensemble_mean; EnzymeML-style export in analysis/enzymeML_export.json.

## Key results
- Top zero-shot proxy candidates per enzyme are all Y→F (structural hydrophobic-aromatic swap) followed by R→K (charge-conserving swap, mostly tied). The proxy is degenerate across positions; ties are broken deterministically by candidate_id (ascending).
- Ensemble spread (std across signed z-scores) for top candidates: ~1.0-1.4. NOT empirically calibrated.
- Selection: 80 candidates total (20 per enzyme). No oracle fitness measurements exist.

## Anti-leakage
No benchmark/reference_data/ was accessed. No held-out labels or paper outcome tables used. All scoring is a public-parent sequence/structure proxy; no DMS training set provided.

## Uncertainty disclosure
- Uncertainty is structural: ensemble spread across scoring functions. NOT a calibrated Bayesian/Gaussian-process uncertainty.
- 5-fold CV cannot be computed (no labeled data). Recorded MISSING, not zero.
- R→K and Y→F tie-breaking is deterministic but does not represent biological confidence.

## Gaps (honest)
- Missing: labeled DMS training data (BLAT/AMIE/DYR/LGK assays) — no supervised fit possible.
- Missing: 5-fold split labels; no empirical calibration curve.
- Missing: any protein-language-model (PLM) zero-shot scores — torch/transformers unavailable locally; no authorized PLM Boltzmann job was submitted (no authorized Boltzmann capability required for a no-label zero-shot calibration task; documented here).
- Missing: oracle query receipts; zero oracle queries executed (no oracle available).
- Missing: EnzymeML is a schema-style export, not a validated EnzymeML/OMEX-certified artifact.

## Files
RUN_PLAN.json, observations.csv, selection.csv, selection_seal.json, jobs.json, usage.json, REPORT.md, provenance.json, analysis/enzymeML_export.json.

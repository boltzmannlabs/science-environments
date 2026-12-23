# EDE-01 — TEM-1 β-Lactamase Zero-Shot Fitness Ranking — Report

## Objective
Zero-shot ranking of all single-substitution variants of E. coli TEM-1 β-lactamase (1BTL parent) under the ProteinGym `DMS_substitutions` assay BLAT_ECOLX_Stiffler_2015 definition. No supervised labels, splits, or held-out reference data were accessed at any stage.

## Parent
- 1BTL chain A (mature TEM-1), 263 aa, sha256 = 9e30a38b...
- Mature position 1 = Ambler position 26; Ambler = mature + 25.
- Protected catalytic residues (Ambler 70/73/130/166) map to mature positions 45 (S), 48 (K), 105 (S), 141 (E). All four confirmed against the parent sequence.

## Method
- Zero-shot scorer: ESM2-t12-35M-UR50D (fair-esm 2.0.0, local checkpoint), single forward pass.
- Score = mean per-residue log-likelihood over the 263-residue sequence.
  - Parent mean per-residue log p = -5.291557.
  - y_pred = logp(mutant) - logp(parent). Higher = more plausible = higher predicted fitness.
- All 263 × 19 = 4997 non-WT single-substitution variants were scored. No supervised fitting, no validation split, no hyperparameter tuning.
- Device: NVIDIA GeForce RTX 3090 (cuda:0). Runtime ≈ 22.7 s total.

## Distribution (all 4997 variants)
- min y_pred = -0.0504
- max y_pred = +0.0936
- mean y_pred = +0.00641
- population std = 0.01814
- Protected variants (76): mean +0.02424 (higher mean because protected-position mutations are concentrated in catalytic-loop positions where most substitutions are deleterious — note this is a coarse zero-shot signal, not a measured fitness).

## Selection
Top 10 non-protected variants by descending y_pred (ties broken by candidate_id ascending):

  1. p42:P>F   (Ambler 67)   y_pred = +0.09356
  2. p138:D>L  (Ambler 163)  y_pred = +0.08906
  3. p47:F>T   (Ambler 72)   y_pred = +0.08629
  4. p137:L>D  (Ambler 162)  y_pred = +0.08388
  5. p137:L>G  (Ambler 162)  y_pred = +0.07846
  6. p42:P>M   (Ambler 67)   y_pred = +0.07579
  7. p200:L>G  (Ambler 225)  y_pred = +0.07536
  8. p16:G>I   (Ambler 41)   y_pred = +0.07506
  9. p16:G>V   (Ambler 41)   y_pred = +0.07489
  10. p131:G>L (Ambler 156)  y_pred = +0.07377

## Honest caveats
- This is a zero-shot / no-label ranking. No experimental fitness values were available; therefore no Spearman ρ, RMSE, or NDCG can be honestly reported. Ranking is by ESM2 likelihood ratio only.
- ESM-2 is not a fitness predictor per se; this ranking is descriptive of sequence plausibility under the pretrained protein language model, not under an ampicillin-selection assay.
- The chosen model (ESM2-t12-35M) is deliberately small (35M params); larger checkpoints (150M, 650M) were not used to keep runtime bounded on one GPU.
- Protected-position variants are excluded from selection by rule but are still present in observations.csv.
- No held-out / benchmark reference data was accessed, per the task isolation rule. benchmark/reference_data/ was never opened.

## Reproducibility
- All inputs are under ./inputs/ with their sha256 recorded in provenance.json.
- Scoring script: work/score.py (deterministic; no RNG; torch.no_grad; single seed).
- Run plan: RUN_PLAN.json (frozen before any scoring; SHA-256 recorded).

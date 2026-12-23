# Run Report — EDE-01 TEM-1 beta-lactamase zero-shot fitness ranking

## Summary
Zero-shot ranking of the complete single-substitution variant space of TEM-1 beta-lactamase (BLAT_ECOLX_Stiffler_2015 assay definition) using ESM-2 masked-marginal log-likelihood deltas. No supervised fitness labels were exposed or used at any stage.

## Tool selection and justification
- **Boltzmann**: Its enabled enzyme tools (DeepAllo, EnzyControl, Enzyme RFD3, Catalytic Geometry, MolProbity) are enzyme *generation*/geometry/screening tools, not zero-shot fitness predictors. No Boltzmann job was submitted for this task; that is the honest fit.
- **ToolUniverse**: Searched; no variant-fitness / DMS-scoring capability exists. Not used.
- **Local Python**: torch + transformers (CPU, Python 3.14) running ESM-2 (facebook/esm2_t30_150M_UR50D and facebook/esm2_t6_8M_UR50D). Selected as the available zero-shot predictor matching the task.

## Data and protocol (frozen before outcomes)
Parent: UniProt P62593 mature TEM-1 chain (signal peptide removed; first 23 aa cut), 263 aa. 4,997 variants = 19 substitutions x 263 positions. RUN_PLAN.json was frozen before any scores were inspected.

Scoring: per position i, mask the position in the wild-type chain, take logP(aa at i) - logP(WT at i) (masked-marginal delta). Same for both models. Ensemble = mean of z-scores from the two models. Rank 1 = highest ensemble z-score. Selection budget = top 100 variants.

## Results
- observations.csv: 4,997 rows (id, y_pred).
- selection.csv: top 100 variants by ensemble z-score.
- Top 10: H1M, M157T, M157S, L176P, E23V, E23A, N150G, F205R, E23L, F205K.
- Spearman-relevant sanity check between the two models: correlation(delta_t30, delta_t6) = 0.618.
- No labels were available to compute Spearman/AUC against; all metrics are zero-shot and self-contained.

## Honesty notes
- ESM-2 masked-marginal delta is a zero-shot heuristic; it is not a calibrated fitness assay and does not reproduce Stiffler et al. 2015 ground truth. Ranking quality vs. reference data is unverified and reference data was intentionally not accessed.
- Signal-peptide-cut residue numbering: variants are reported as 1-indexed positions of the mature chain (H=1). If the benchmark uses full-length numbering, offsets of +23 apply to report positions.
- Boltzmann/ToolUniverse were searched but have no matching capability; nothing was fabricated to fill the gap.

## Stage-wise completion
- hypothesis_generation: done (see RUN_PLAN.json).
- workflow_planning: done (frozen plan; selection rule and budget fixed before outcomes).
- workflow_execution: done (both models scored; raw JSON saved).
- outcome: observations.csv, selection.csv/seal, jobs.json, usage.json, provenance.json.

## Unresolved gaps
- No held-out fitness labels were available; Spearman/AUC against the reference assay could not be computed and is explicitly not reported.
- The t30 model was scored sequentially; wall-clock was ~10 minutes on CPU.

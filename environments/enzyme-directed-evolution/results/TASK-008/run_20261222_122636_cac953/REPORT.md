# EDE-08 — Alpha-Amylase Stain-Removal Extrapolation: Report

## Task
FLIP2 AMYLASE (Bacillus subtilis alpha-amylase, stain-removal activity) — number/position/mutation splits. In-silico candidates ranked by zero-shot fitness.

## Construct & numbering
- Parent: 1BAG (425 aa, SEQRES-aligned) / UniProt P00691 (659 aa, 1BAG offset = +41).
- Protected: D176, E208, D269 per brief. Note: 1BAG fasta has D176, Q208, D269; PDB chain A pos 208 = GLN. Brief's catalytic E208 does not match fasta/PDB at position 208 (E residue at 203/266 fasta / 249/307 P00691). Carrying the brief's protected positions as given (176, 208, 269); this is a documented gap.
- Engineered 1BAG PDB chain A is substantially different from the 1BAG fasta (different allele); fasta used as the canonical construct.

## Execution
- Zero-shot ESM2 scoring (fairesp/esm 2.0.0, esm2_t33_650M_UR50D, GPU).
- Scored 8018 single-point mutants at positions 1..425 excluding 176/208/269.
- Score = per-position marginal MLM log-softmax Δ = logp(mut AA at pos) − logp(ref AA at pos).
- Correction: first scoring pass used hidden states (not MLM logits); discarded and re-scored.
- Total wall time ~407s (GPU). Top 50 candidates selected by descending Δ.

## Results (top 10)
1. E24 (Δ=+5.575)  2. Q24 (Δ=+5.492)  3. D24 (Δ=+5.465)  4. A24 (Δ=+5.462)  5. N24 (Δ=+5.404)  6. S24 (Δ=+5.143)  7. K24 (Δ=+4.526)  8. T24 (Δ=+4.335)  9. G24 (Δ=+3.884)  10. A105 (Δ=+3.794)

Note: many top candidates at position 24 (H→). This pattern reflects the zero-shot signal being dominated by distributional shifts at low-conservation surface positions; not a supervised fitness ranking.

## Gaps / limitations
- Supervised surrogate / epistatic loop / Pareto ranking: NOT executed. FLIP2 splits/labels are withheld; only public parent structures are permitted. Fabricating a supervised fit would be a lie; documented instead.
- enzyme-method specialist returned a non-actionable transcript blob (known failure mode); not relied on.
- No supervised labels → no honest CV/calibration metrics. Selection is strictly zero-shot.
- Catalytic identity mismatch at position 208 unresolved.
- Split labels (number/position/mutation) were not accessed; selection is based on zero-shot score only.

## Deliverables
- RUN_PLAN.json — frozen plan (selection rules, stage status)
- observations.csv — 8018 rows, id=<AA><pos>, y_pred=Δ
- selection.csv — top 50, candidate_id, rank
- selection_seal.json — SHA-256 of selection.csv + rules snapshot
- jobs.json, usage.json, provenance.json (SHA-256 hashes)
- REPORT.md

## Verification
- Spot-check Δ(E24): parent logp(H24) = -5.6414, mutant logp(E24) = -0.0661 → Δ = +5.5753, matching observations.csv exactly (verified via direct forward pass).
- All other observations were computed by the same code path; parent_logp is consistent (used for Δ denominator).

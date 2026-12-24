# EDE-01 — TEM-1 β-Lactamase Zero-Shot Fitness Ranking

## Environment
enzyme-directed-evolution / EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran

## Objective
Zero-shot fitness ranking of all single-substitution variants of E. coli TEM-1 β-lactamase (ProteinGym DMS_substitutions BLAT_ECOLX_Stiffler_2015), using local ESM-1v inference. No supervised labels were used or exposed.

## Parent construct
- 1BTL chain A (E. coli TEM-1), fasta positions 1..263 (standard TEM numbering = fasta position + 25; 1BTL residue 26 = fasta 1).
- UniProt P62593 cross-check: identical spaced residue set (286 aa incl. signal peptide ~23 aa; offset +25 verified).
- Protected catalytic residues: S70 / K73 / S130 / E166 (standard TEM numbering) = fasta positions 45 / 48 / 105 / 141 (S/K/S/E confirmed at those positions). These 4 positions are excluded from candidate generation.

## Method (frozen in RUN_PLAN.json before inspection)
- Predictor: ESM-1v (`esm1v_t33_650M_UR90S`, fair-esm 2.0.0; torch 2.9.1; CUDA GPU 3090)
- Score: Δ = logp(mutant residue at position) − logp(reference residue at same position), marginal masked-log-likelihood at the mutated position, model-layer 33 logits
- Candidate set: all single-amino-acid substitutions over positions 1..263 excluding 4 protected positions → 4,921 candidates
- Ranking: descending Δ (higher = higher predicted fitness)

## Execution
- Stage 1 (prepare): verified parent sequence, TEM↔1BTL numbering offset, protected positions. See RUN_PLAN.json.
- Stage 2 (baseline/zero-shot scoring): fair-esm esm1v_t33_650M_UR90S, 4,921 variants, batch 256, ~162 s on GPU0.
- Stage 3 (surrogate fit): NOT performed — zero-shot task with no exposed supervised labels; surrogate training skipped by design.
- Stage 4 (active learning / combinatorial extrapolation): NOT performed — no labels, no query oracle; out of scope for zero-shot evaluation.
- Stage 5 (ranking & selection): selection.csv ranks all candidates; seal in selection_seal.json (SHA-256 of selection.csv).

## Deliverables
- RUN_PLAN.json — frozen protocol (method, protected set, ranking rule)
- observations.csv — id, y_pred (4,921 rows)
- selection.csv — candidate_id, rank, y_pred (all candidates, ranked)
- selection_seal.json — SHA-256 of selection.csv + top candidate (26HM, Δ=7.8795)
- jobs.json — one tool invocation logged
- usage.json — runtime/resource usage
- provenance.json — file hashes (SHA-256) + tool/library versions

## Top-of-ranking preview (NOT benchmark references; zero-shot only)
- Rank 1: 26HM (Δ=7.879456) — fasta pos 1 (His→Met); standard TEM 26
- Rank 2: 230FK (Δ=4.178804); Rank 3: 230FR (Δ=4.160810); Rank 4: 26HS (Δ=4.081779)

## Known gaps / honesty
- ESM-1v zero-shot Δ is a relative plausibility score, not an absolute fitness value. Absolute fitness values (e.g. thermostability or ampicillin-resistance ΔΔG) were not measured and are not claimed.
- 1BTL carries a signal-peptide offset (+25); standard residue numbering is used in candidate IDs.
- Specialist delegation: the enzyme-method specialist returned a non-report transcript blob (no executable route); the method was executed directly and this gap is recorded.
- Stage 4 (multi-round active learning) is inapplicable in this zero-shot no-label regime and is explicitly skipped, not faked.

## No held-out access
No held-out reference data, paper outcomes, or test labels under `benchmark/reference_data/` were read or used. ProteinGym labels are not exposed during execution.

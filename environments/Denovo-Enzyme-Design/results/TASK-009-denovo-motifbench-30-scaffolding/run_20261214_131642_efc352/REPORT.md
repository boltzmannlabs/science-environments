# TASK-009 Report — MotifBench 30-Case Motif Scaffolding

## Summary
- Task: TASK-009 Standardized 30-Case Motif Scaffolding + an appropriate computational tool Novelty
- Status: PARTIAL — no qualifying de novo designs across the executed cases.
- Budget/scope: Two cases (01_1LDB, 02_1ITU, both group 1) executed end-to-end. The full 30-case / 100-scaffold / 8-sequence evaluation was not completed.

## Workflow executed (real Boltzmann tools)
1. Public MotifBench test cases downloaded from blt2114/MotifBench (public spec — NOT held-out reference data).
2. For each case: upload motif PDB → RFD3 (rfd3_agent) → HyInv-2 (hyinv_agent) for fixed-backbone inverse folding → predicted fold (Boltz-2).
3. Local Kabsch RMSD metrics (motif RMSD over N/CA/C; sc RMSD over CA) computed in Python.

## Results

| Candidate | motif RMSD | sc RMSD | pLDDT-like | Success |
|-----------|-----------:|--------:|-----------:|---------|
| case01_round1_s0_design0 | 3.55 Å | 11.23 Å | 56.7 | NO (>1.0 / >2.0) |
| case01_round3_s0_design0 | 2.77 Å | 12.59 Å | 53.0 | NO (>1.0 / >2.0) |
| case02_round1_s0_design0 | 2.00 Å | 1.60 Å | 86.3 | NO (>1.0 motif) |
| case02_round1_s1_design0 | 2.79 Å | 2.30 Å | 85.8 | NO (>1.0 / >2.0) |

All candidates FAIL the MotifBench success criterion (motif_rmsd ≤ 1.0 Å AND sc_rmsd ≤ 2.0 Å).
Selection is sealed as an empty CSV (NO_QUALIFYING_DESIGNS).

## Honest gaps
- Only 2 of 30 cases executed; 28 cases not executed.
- Case 01 RFD3 round_1 rejected/accepted; case 02 RFD3 accepted 3 scaffolds (round_1_s0, round_1_s1, round_2_s0), of which only round_1_s0 and round_1_s1 were inverse-folded and predicted.
- AlphaFold Monomer (ColabFold, Protein_Structure_Prediction_agent) returned only confidence CSV with no coordinates — not used for RMSD metrics. Boltz-2 was used for coordinates.
- pLDDT-like values are mean B-factor from Boltz-2 PDB output, not a true pLDDT; AlphaFold pLDDT 61.7 (pTM 0.56) was recorded for case 01 design0 but does not represent coordinates.
- Foldseek-Cluster unavailable locally; greedy clustering/novelty not performed.
- RFD3 scaffolds preserve the input motif (RMSD ≈ 0.015 Å for case 01 round_1) — the failure is in the predicted fold, not in scaffold generation.
- Only 1 designed sequence per scaffold (out of 2) was predicted.

## Held-out isolation
benchmark/reference_data/ was never opened. No held-out labels or reference winners were accessed.

## Reproduction
MotifBench public data in motifbench/; RFD3 scaffolds in scaffolds_01/ and scaffolds_02/; predicted PDBs in scaffolds_*/predicted_*.pdb; raw outputs in <local-workspace-path> See provenance.json for SHA-256 hashes.

# Scope erratum and benchmark-source reconciliation — benchmark recovery 20261126T050919Z

Run: benchmark recovery for task_011_il17a_igdesign_cdr_redesign (new recovery ledger; the old completed ledger is NOT recovery completion).
Model/provider: hy4-flash-free / opencode-go.
Science generated: none. No model inference, no target change.

## Identity gate (BM11-01/02)

The original task requires the exact human IL-17A construct with a verified reference complex. Primary-source research (phase1 identity gate + reconciliation v2, with positive/negative HTTP controls) establishes:

- The released `Afasevikumab-IL17A.csv` (SHA-256 `71aeb844…dd44`) is authentic binding data, but "IL17A" is an assay label, not verification of the structural antigen identity.
- The only deposited Afasevikumab experimental complex is PDB 6PPG; its antigen chains F/G are IL-17F (UniProt Q96PD4), not IL-17A (Q16552). As of 2026-11-26 no experimental IL-17A + Afasevikumab verified VH/VL complex (chain IDs, residue map, construct boundaries, isoform) is available in the declared inputs, PDB, RCSB/PDBe or SAbDab.
- The prior run conditioned IgDesign on 6PPG chain F (IL-17F) and Boltz-2 evaluation was antigen-free. Its AAR and Fv/CDR scRMSD values remain legitimate sequence-recovery and geometry measurements under that actual scope; they are not IL-17A binding evidence.

## Released values are context-only (BM11-03)

Reference.md transcription from the hashed CSV is exact: 20/20 values at 4 decimal places. The released rows use different predictors/protocols:

| Predictor | HCDR1 | HCDR2 | HCDR3 | HCDR123 | Fv |
| --- | --- | --- | --- | --- | --- |
| ABB2 | 0.4138 | 0.4536 | 0.5041 | 0.4705 | 0.4109 |
| ABB3 | 0.4568 | 0.3973 | 1.5672 | 1.1488 | 0.7100 |
| ABB3-LM | 0.5392 | 0.4715 | 1.1320 | 0.8769 | 0.6760 |
| ESMFold | 1.0242 | 2.6093 | 3.6162 | 2.9159 | 1.5575 |

All values are Å, lower is better, and are source-reported, not executed here. Predictor disagreement is preserved (e.g. ABB2 Fv 0.4109 vs Boltz-2 native control 0.6316; ABB3 HCDR3 1.5672 vs Boltz-2 native HCDR3 0.4902). They are reference context only and must not be pooled, averaged or selected toward a favorable predictor. A matched ABB2 re-evaluation under a frozen protocol is provided separately in `matched_scrmsd_v1.json`; it measures antigen-free 6PPG geometry only and is not the published benchmark reproduction or an IL-17A result.

## Scope conclusion

Exact-IL-17A target completion remains BLOCKED on a precise missing input (see `il17a_target_blocker_v1.md`). This erratum does not certify the original task as scientifically complete; it records honest scope for existing results.

# IL-17A target-input blocker (WF-D1) — fail-closed

Run: benchmark recovery 20261126T050919Z. Recovery ledger stage `S_target_blocker_v1`.

## Exact missing item

An authoritative **experimental** IL-17A + Afasevikumab verified VH/VL complex is required, with all of:
- chain IDs for the IL-17A construct and the antibody heavy/light chains,
- residue mapping (including any insertion codes) for the antibody and antigen,
- exact IL-17A construct boundaries and isoform (IL17A mature form vs other),
- verified Afasevikumab VH/VL sequence pair.

This input is **absent** from the declared task inputs, the pinned IgDesign release assets, PDB/RCSB/PDBe and SAbDab as of 2026-11-26 (phase1 identity gate + reconciliation v2, with positive/negative query controls). 6PPG is an IL-17FF (IL-17F, UniProt Q96PD4) complex; the released CSV's "IL17A" label is an assay label only.

## Decision

- WF-D1 (exact experimental IL-17A arm) is HARD-BLOCKED. No design or evaluation stage is authorized; no target substitution, no guessed isoform/pose, no relabel of old IL-17F-conditioned or antigen-free scores.
- WF-C1 (predicted IL-17A complex arm) is separate and BLOCKED pending explicit owner authorization of a predicted-complex experiment with its own in-run native control. Not started.
- Recovery completion criterion 1 is satisfied by recording this precise blocker; the original IL-17A scientific objective remains **blocked, not complete**.

## Evidence

- `research/phase1_identity_gate_v1/phase1_identity_gate_record_v1.json` (run sa-0-70f2a3f5)
- `research/phase1_identity_reconciliation_v2/identity_reconciliation_v2_record.json` (run sa-0-f4cf36ae)
- `research/phase1_independent_evidence_review_v1.json` (run sa-0-c83f9e61, findings REVIEW.002/003)

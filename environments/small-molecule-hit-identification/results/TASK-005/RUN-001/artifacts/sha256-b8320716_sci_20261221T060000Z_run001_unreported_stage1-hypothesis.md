# Stage 1 — Hypotheses & Falsifiable Criteria

## Objective
Identify a Top-10 shortlist of FDA-approved small-molecule drugs that are repurposable BCL-2 inhibitors for glioblastoma/glioma, balancing:
(a) strong BCL-2 binding, (b) BCL-2 vs BCL-xL selectivity (platelet-sparing), (c) CNS/BBB suitability, (d) clinical safety/feasibility, (e) chemical class diversity.

## Hypotheses
H1: A meaningful fraction of the curated ~4,000 FDA-approved-small-molecule ChEMBL library (~3,400 parsing cleanly) shows Vina-scored poses in the BCL-2 BH3 groove (PDB 6O0K, venetoclax-calibrated) competitive with or near venetoclax-like scoring.
H2: Sub-selective BCL-2 inhibitors (tight vs BCL-2, weak vs BCL-xL) exist among approved drugs; the 6O0K/6VWC pocket volumes and electrostatics differ enough to allow selectivity.
H3: CNS-penetrant approved drugs (low PSA, moderate MW, appropriate LogP) are enriched among repurposing-friendly candidates and will overlap glioma indication.
H4: Drugs with established oncology/glioma-relevant indications (or otherwise tolerable) and clean safety profiles will emerge as translational candidates even if docking scores are moderate.

## Selectivity / repurposing risks
- Platelet toxicity: pan-BCL2 inhibitors (Venetoclax-like) cause thrombocytopenia via BCL-xL/MCL-1 engagement in platelets; top candidates must prefer BCL-2.
- BCL-xL is ~80% identical at the BH3 groove; selectivity margins are small, so docking-score deltas must be interpreted with caution.
- Clinical safety/CNS: many glioma-active approved drugs (e.g., temozolomide) are not BCL-2 binders; naive repurposing may find molecules that do not actually engage the groove.
- Docking scores are estimates; rankings require QC + pose inspection and do not constitute measured affinity.
- Experimental noise: Vina pose enrichment is plausible but the state of the art is weak for non-kinase targets.

## Falsifiable success criteria
S1: Quantitative screen: ≥ 100 approved drugs receive a docking pose + score against BCL-2 (6O0K) and BCL-xL (6VWC), with QC (protonation, pose validation, energy range sanity).
S2: Venetoclax (6O0K co-crystallized reference) is re-docked as positive control; its score must be in a plausible range.
S3: Top-10 shortlist with explicit metrics and a diversity-enforced selection: no more than 2 candidates from the same pharmacological class where possible.
S4: Every Top-10 entry has an audit trail: SMILES, docking scores, selectivity delta, CNS/ADMET descriptors (MW, PSA, LogP), and primary indication — no fabricated values.

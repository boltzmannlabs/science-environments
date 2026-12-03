# Workflow — run_002_igdesign_20261123_115029_258435 (WF-A igdesign_codesign)

Hypothesis: LM inverse folding (ESM-2 3B + igMPNN) on the fixed 1N8Z complex, conditioned on the paired light chain and HER2, samples CDR sequences more compatible with the crystal paratope-epitope geometry than per-chain antibody-MPNN (run_001). Backbone fixed; framework protected; edits confined to mask (a) (47 positions).

Stages: S0 freeze/prep (hash manifest; ANARCI-verified index map) -> S1 igdesign generation (reused accepted platform job; CDR windows verified equal to mask) -> S2 candidate verification + dedupe + frozen-rule selection (8 + reference) -> S3 EV-0 reference-first lane gate (local Boltz2 trimer; recall_A 1.000) -> S5 candidate trimers (identical protocol) -> S6 confidence + Prodigy dG -> S7 retention A-D + clashes + frozen PASS gate -> S8 bundle (R1-R4 rows) -> S9 publication.

Selection criteria (frozen pre-evaluation): mean 6-CDR CE loss ascending with diversity caps; final rank key: mean Prodigy dG ascending among gate-passing, tie-break mean pair ipTM. Controls: unmodified reference through every stage in the same batch.
Full details: see the task-local execution ledger (plan 2d53c9e9...) and research returns.

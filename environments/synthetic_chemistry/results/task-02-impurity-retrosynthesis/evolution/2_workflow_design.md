# Task 02 — Workflow design

**Phase status:** **Completed (designed and executed)**

## Planned workflow

| Phase | Planned work |
|---|---|
| 1. Confirm connectivity/stereo/form | Preserve original route IDs |
| 2. Generate/retrieve authorized model paths | RDKit root/SMILES checks; record atom-source gaps |
| 3. Audit every path | Bond changes, functional-group compatibility, conditions, byproducts, isolation, safety |
| 4. Inspect named references | Compare actual substrates/products, not reaction labels |
| 5. Backward material balance | Include final recovery and INR packs only when defensible |
| 6. Record outputs and gap plan | Outputs, achieved metrics, held routes, gap/recovery plan |

## Tools and methods planned

| Stage | Tool/method |
|---|---|
| Route generation | Boltzmann `retrosynthesis` (historical) |
| RDKit checks | local RDKit |
| Literature review | documentary review of public patents/papers |
| Cost accounting | dated supplier packs where available (not present) |

## Parameters / configuration

- A: 12 paths / 38 reaction nodes; M: 7 paths / 21 nodes (A/M subset).
- Racemic parent: 7 routes / 25 step comparisons (separate recovered run).
- Osimertinib identity proposal: held; no generated export.
- Scope: 100 g/≥95% purity/INR planning basis.

## Explicit acceptance criteria

- All returned paths and original IDs represented.
- Reference table lists actual papers/patents with precise evidence class.
- Defensible lead/backup or explicit no-winner; no aggregate score masks a gap.
- 100 g/≥95% basis stated; INR scenario OR not-estimable rationale.
- Identity/purity, yield, impurity purge, reproducibility and safety plan separated from completed computational work.
- Links and numerical summaries agree; null for missing metrics.

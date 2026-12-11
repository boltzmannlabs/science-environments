# Task 113 — Dielectrocapillarity: electric-field-gradient control of polar fluids at microscales

Folder identifier: `task-113-dielectrocapillarity-fluid-control`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Dielectrocapillarity for exquisite control of fluids.". *Nature communications* 2026 Feb 12. doi: 10.1038/s41467-026-69482-1. PMID: 41680166. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that electric field gradients (EFGs), not uniform fields, induce dielectrophoretic forces that provide exquisite, charge-free control of polar fluids at the microscale — a mechanism largely unexplored due to the absence of microscale EFG generation and measurement methods. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the fluid-control baseline (uniform-field reorientation vs ion migration; the microscopic-EFG gap) and the dielectrocapillarity concept; (2) Trace the EFG-based control mechanism (dielectrophoretic force on polar fluids, patterned-electrode and heterostructure field shaping) and its control outcomes; (3) Enumerate control liabilities (field-gradient fabrication, Joule heating, fluid-compatibility limits) with plausibility labels; (4) Assess which microfluidic-control parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Microfluidics / dielectrophoretic fluid control |
| Source PMID | 41680166 |
| Reaction/process class | Dielectrocapillarity: electric-field-gradient control of polar fluids at microscales |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- water: `O` (H2O)
- ethanol: `CCO` (C2H6O)
- cyclohexane: `CC1CCCCC1` (C7H14)
- patterned-electrode fragment (Al): `[Al]` (Al)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): dielectrocapillarity for fluid control (Nat. Commun. 2026); electric field gradients vs uniform fields; dielectrophoretic force on polar fluids; nanoporous materials, biological membranes, patterned electrodes, vdW heterostructures; microscopic-EFG gap. Specific data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: device fabrication; fluidic experiments; field profiling. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Baseline documented (uniform vs gradient field distinction).
2. Memo explains dielectrophoretic force and EFG shaping logic.
3. Liability list includes Joule heating with plausibility label.
4. Parameter audit marks device fabrication as unenactable.
5. No control-performance number invented; paper values evaluator-only.

## Known limitations

- Device fabrication and fluidic experiments are outside the toolset.
- Field-gradient profiles are not tool-representable.
- Dielectrophoretic-force prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| device fabrication | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| fluidic experiments | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| field profiling | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Dielectrocapillarity for exquisite control of fluids.". *Nature communications* 2026 Feb 12. doi: 10.1038/s41467-026-69482-1. PMID: 41680166.

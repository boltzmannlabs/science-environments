# Task 75 — Photolithographic Micro-QLED fabrication for color-conversion microdisplays: pixel-definition audit

Folder identifier: `task-075-micro-qled-photolithography`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Photolithographic fabrication of high-resolution Micro-QLEDs towards color-conversion microdisplay.". *Light, science & applications* 2025 Oct 20. doi: 10.1038/s41377-025-02000-y. PMID: 41111095. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that photolithographic patterning of QD color converters combined with blue Micro-QLED electroluminescence enables high-resolution full-color microdisplays. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the fabrication sequence (pre-patterned template, QD deposition, photolithographic transfer, EL device integration); (2) Reason about how pixel definition affects color purity and resolution, comparing with the paper's panel results; (3) Enumerate fabrication liabilities (QD photodegradation, pixel crosstalk, template adhesion) with plausibility labels; (4) Assess which display-fabrication parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | QLED / microdisplays |
| Source PMID | 41111095 |
| Reaction/process class | Photolithographic Micro-QLED fabrication for color-conversion microdisplays: pixel-definition audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- perovskite QD fragment analog: `[Pb]` (Pb)
- photoresist fragment (novolak): `CC(C)C1=CC(O)=CC1` (C8H12O)
- blue emitter fragment: `Nc1ccc(Nc2ccccc2)c(Nc2ccccc2)c1` (C18H17N3)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): photolithographic Micro-QLED fabrication (Light Sci. Appl. 2025); blue Micro-QLED EL + red-green QD color converter; pre-patterned templates; high-resolution full-color microdisplay. Panel data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: Micro-QLED fabrication; display characterization; QD synthesis. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Fabrication sequence covers all stages in order.
2. Pixel-definition reasoning links definition to color purity/resolution.
3. Liability list includes QD photodegradation with plausibility label.
4. Parameter audit marks device fabrication as unenactable.
5. No efficiency/resolution number invented; paper values evaluator-only.

## Known limitations

- QLED device fabrication is outside the toolset.
- Quantum-dot materials are not SMILES-representable.
- Display performance prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| Micro-QLED fabrication | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| display characterization | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| QD synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Photolithographic fabrication of high-resolution Micro-QLEDs towards color-conversion microdisplay.". *Light, science & applications* 2025 Oct 20. doi: 10.1038/s41377-025-02000-y. PMID: 41111095.

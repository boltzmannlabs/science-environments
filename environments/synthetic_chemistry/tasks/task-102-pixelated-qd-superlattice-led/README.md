# Task 102 — Pixelated quantum-dot superlattice LEDs: spatially-coherent film fabrication audit

Folder identifier: `task-102-pixelated-qd-superlattice-led`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Pixelated quantum-dot superlattice LEDs.". *Nature* 2026 Apr. doi: 10.1038/s41586-026-10392-z. PMID: 41986716. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that a scalable strategy for fabricating pixelated perovskite QD superlattice LEDs achieves spatially defined, structurally coherent thin films, unlocking collective optoelectronic properties of QD superlattices for high-resolution displays. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the QD-superlattice concept (collective optoelectronic properties vs disordered solids) and fabrication challenge; (2) Trace the pixelated PeQD superlattice fabrication strategy and its structural-coherence mechanism; (3) Enumerate fabrication liabilities (pixel-definition fidelity, superlattice ordering, device integration) with plausibility labels; (4) Assess which QLED-fabrication parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | QLED / quantum-dot superlattices |
| Source PMID | 41986716 |
| Reaction/process class | Pixelated quantum-dot superlattice LEDs: spatially-coherent film fabrication audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- PbX6 octahedron fragment: `[I-].[I-].[Pb+2]` (I2Pb)
- ligand fragment (oleic acid): `CCCCCCCCC=CCCCCCCCCC(=O)O` (C19H36O2)
- template fragment (photoresist analog): `CC(C)C1=CC(O)=CC1` (C8H12O)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): pixelated quantum-dot superlattice LEDs (Nature 2026); scalable pixelated perovskite QD superlattice fabrication; spatially defined structurally coherent thin films; high-resolution displays. Device data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: QD synthesis; superlattice device fabrication; display testing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Superlattice concept documented (collective vs disordered properties).
2. Fabrication memo explains pixelation and structural coherence.
3. Liability list includes superlattice ordering with plausibility label.
4. Parameter audit marks device fabrication as unenactable.
5. No performance number invented; paper values evaluator-only.

## Known limitations

- QD superlattice device fabrication is outside the toolset.
- QD superlattice structures are not SMILES-representable.
- Collective optoelectronic property prediction is not supported.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| QD synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| superlattice device fabrication | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| display testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Pixelated quantum-dot superlattice LEDs.". *Nature* 2026 Apr. doi: 10.1038/s41586-026-10392-z. PMID: 41986716.

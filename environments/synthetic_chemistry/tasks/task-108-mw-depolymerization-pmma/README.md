# Task 108 — Microwave-assisted catalyst-free depolymerization of RAFT-terminated PMMA: green-recycling audit

Folder identifier: `task-108-mw-depolymerization-pmma`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Microwave-Assisted Depolymerization of Polymethacrylates.". *ACS macro letters* 2025 Jul 15. doi: 10.1021/acsmacrolett.5c00291. PMID: 40540726. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that catalyst-free microwave-assisted depolymerization of RAFT-terminated polymethacrylates in methanol (dual-functional cosolvent: microwave absorption and benign medium) enables efficient, eco-friendly recycling of PMMA across molecular weights and RAFT end-groups. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the PMMA recycling baseline (thermal/mechanical recycling, solvent-based approaches) and the catalyst-free microwave route; (2) Map the depolymerization design (methanol cosolvent function, RAFT end-group effects — dithiobenzoate vs trithiocarbonate, Mn 5k-17k) to monomer-recovery outcomes; (3) Enumerate process liabilities (end-group dependence, monomer purity, scale-up heating) with plausibility labels; (4) Assess which recycling-process parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Polymer recycling / microwave depolymerization |
| Source PMID | 40540726 |
| Reaction/process class | Microwave-assisted catalyst-free depolymerization of RAFT-terminated PMMA: green-recycling audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- MMA monomer fragment: `C=C(C)C(=O)OC` (C5H8O2)
- methanol: `CO` (CH4O)
- dithiobenzoate end-group fragment: `S=C(S)Sc1ccccc1` (C7H6S3)
- trithiocarbonate end-group fragment: `CSC(=S)Sc1ccccc1` (C8H8S3)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): microwave-assisted catalyst-free depolymerization of RAFT-terminated polymethacrylates (ACS Macro Lett. 2025); methanol dual-functional cosolvent; PMMA Mn ~5k/12k/17k; dithiobenzoate and trithiocarbonate end-groups. Specific yield data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: depolymerization experiments; monomer purification; MW reactor operation. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Baseline documented with catalyst-free advantage stated.
2. Design map links methanol function and end-group type to outcomes.
3. Liability list includes end-group dependence with plausibility label.
4. Parameter audit marks depolymerization experiments as unenactable.
5. No monomer-yield number invented; paper values evaluator-only.

## Known limitations

- Depolymerization experiments are outside the toolset.
- Microwave-heating and monomer-recovery yields are not predicted by current tools.
- Polymer microstructure is not SMILES-representable.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| depolymerization experiments | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| monomer purification | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| MW reactor operation | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Microwave-Assisted Depolymerization of Polymethacrylates.". *ACS macro letters* 2025 Jul 15. doi: 10.1021/acsmacrolett.5c00291. PMID: 40540726.

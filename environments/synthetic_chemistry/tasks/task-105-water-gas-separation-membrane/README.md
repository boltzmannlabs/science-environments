# Task 105 — Water as a gas separation membrane: capillary-stabilized liquid membrane audit

Folder identifier: `task-105-water-gas-separation-membrane`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Water as a gas separation membrane.". *Nature communications* 2026 Mar 23. doi: 10.1038/s41467-026-70630-w. PMID: 41872186. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that a membrane platform using liquid water as the selective layer, stabilized in hydrophilic sub-100-nm pores by strong capillary forces, enables efficient gas separation (CO2 capture, biogas upgrading, H2 purification) at feed pressures above the water-lubrication threshold, inspired by how plants absorb CO2 through water. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the gas-separation baseline (polymeric/membrane technologies for CO2 capture, biogas upgrading, H2 purification); (2) Trace the water-membrane design (sub-100-nm hydrophilic pores, capillary stabilization, water selectivity layer) and compare with conventional membranes; (3) Enumerate membrane liabilities (water loss, pressure stability, pore wetting) with plausibility labels; (4) Assess which membrane parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Gas separation / water membrane |
| Source PMID | 41872186 |
| Reaction/process class | Water as a gas separation membrane: capillary-stabilized liquid membrane audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- water: `O` (H2O)
- CO2: `O=C=O` (CO2)
- methane: `C` (CH4)
- dinitrogen: `N#N` (N2)
- pore support fragment (polyimide analog): `O=C1c2ccccc2C(=O)N1c1ccccc1` (C14H9NO2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): water as a gas separation membrane (Nat. Commun. 2026); liquid water selective layer; hydrophilic sub-100-nm pores; capillary forces; plant-inspired CO2 absorption. Specific separation data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: membrane fabrication; gas separation testing; pore characterization. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Baseline documented (CO2 capture, biogas, H2 purification).
2. Design memo explains capillary stabilization and water selectivity.
3. Liability list includes water loss with plausibility label.
4. Parameter audit marks membrane fabrication as unenactable.
5. No separation number invented; paper values evaluator-only.

## Known limitations

- Membrane fabrication and separation testing are outside the toolset.
- Capillary stabilization in nanopores is not tool-representable.
- Gas-selectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| membrane fabrication | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents); NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| gas separation testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| pore characterization | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Water as a gas separation membrane.". *Nature communications* 2026 Mar 23. doi: 10.1038/s41467-026-70630-w. PMID: 41872186.

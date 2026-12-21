# Task 71 — COF membranes: synthesis-strategy to separation-application mapping audit

Folder identifier: `task-071-cof-membrane-separation`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Covalent Organic Framework Membranes: Synthesis Strategies and Separation Applications.". *ACS applied materials & interfaces* 2025 May 14. doi: 10.1021/acsami.5c02556. PMID: 40305289. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that COF membrane synthesis strategies directly control pore size, crystallinity and membrane defect density, determining separation selectivity and permeability. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate COF synthesis strategies and their structure-control levers; (2) Map synthesis strategy to separation application (gas separation, organic solvent nanofiltration, water treatment) with fit labels; (3) Reason about the selectivity-permeability trade-off in COF membranes; (4) Assess which COF-membrane parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | COF / membrane separation |
| Source PMID | 40305289 |
| Reaction/process class | COF membranes: synthesis-strategy to separation-application mapping audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- COF aldehyde linker: `O=Cc1ccc(C=O)cc1` (C8H6O2)
- COF amine linker: `Nc1ccc(N)cc1` (C6H8N2)
- boronic acid linker: `OB(O)c1ccccc1` (C6H7BO2)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): COF membranes synthesis and separation (ACS Appl. Mater. Interfaces 2025); high porosity, tunable pores, crystalline order, chemical stability; selectivity and permeability advantages. Specific data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: COF membrane fabrication; separation testing; defect characterization. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Synthesis strategies cover >=3 types with structure-control levers.
2. Application map links >=2 strategies to separation applications.
3. Trade-off memo explains selectivity-permeability relationship.
4. Parameter audit marks membrane fabrication as unenactable.
5. No separation number invented; review values evaluator-only.

## Known limitations

- COF membrane fabrication and separation testing are outside the toolset.
- COF pore topology is not SMILES-representable.
- Selectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| COF membrane fabrication | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents); NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| separation testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| defect characterization | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Covalent Organic Framework Membranes: Synthesis Strategies and Separation Applications.". *ACS applied materials & interfaces* 2025 May 14. doi: 10.1021/acsami.5c02556. PMID: 40305289.

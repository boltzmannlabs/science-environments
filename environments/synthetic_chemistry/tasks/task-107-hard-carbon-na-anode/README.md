# Task 107 — Hard-carbon sodium-ion anodes: dual storage-mechanism and capacity audit

Folder identifier: `task-107-hard-carbon-na-anode`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"From Sodium Storage Mechanism to Design of High-Capacity Carbon-Based Anode: A Review.". *Materials (Basel, Switzerland)* 2025 May 13. doi: 10.3390/ma18102248. PMID: 40428987. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that hard carbon, with its dual sodium-storage mechanisms — sloping capacity (2.0-0.1 V) from surface/defect adsorption and plateau capacity (<0.1 V) from closed-pore filling and pseudo-graphitic intercalation — is the premier anode for sodium-ion batteries, and that optimized hard-carbon architectures address the key storage challenges. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the dual sodium-storage mechanisms (sloping adsorption vs plateau pore-filling/intercalation) and their voltage ranges; (2) Map hard-carbon structural features (defects, closed pores, graphitic domains) to sloping vs plateau capacity contributions; (3) Enumerate anode liabilities (first-cycle loss, rate capability, full-cell matching) with plausibility labels; (4) Assess which SIB-anode parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Sodium batteries / hard-carbon anodes |
| Source PMID | 40428987 |
| Reaction/process class | Hard-carbon sodium-ion anodes: dual storage-mechanism and capacity audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- graphitic domain fragment: `c1ccc2cc3ccccc3cc2c1` (C14H10)
- defect-site (edge) fragment: `[CH]1C=CC=C1` (C5H5)
- closed-pore fragment (micropore analog): `CC1CCCCC1` (C7H14)
- sodium: `[Na+]` (Na+)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): hard-carbon Na-ion anodes (Materials 2025); sloping capacity 2.0-0.1 V from surface/defect adsorption; plateau capacity <0.1 V from closed-pore filling and pseudo-graphitic intercalation; optimized architectures. Specific capacity data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: electrode fabrication; cell cycling; pore-structure characterization. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Dual mechanisms documented with voltage ranges (2.0-0.1 V sloping; <0.1 V plateau).
2. Map links >=2 structural features to capacity contributions.
3. Liability list includes first-cycle loss with plausibility label.
4. Parameter audit marks cell testing as unenactable.
5. No capacity number invented; review values evaluator-only.

## Known limitations

- Electrode fabrication and cell testing are outside the toolset.
- Hard-carbon nanostructure is not SMILES-representable.
- Sodium-storage capacity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| electrode fabrication | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| cell cycling | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| pore-structure characterization | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"From Sodium Storage Mechanism to Design of High-Capacity Carbon-Based Anode: A Review.". *Materials (Basel, Switzerland)* 2025 May 13. doi: 10.3390/ma18102248. PMID: 40428987.

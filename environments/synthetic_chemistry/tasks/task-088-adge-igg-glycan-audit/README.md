# Task 88 — IgE N-glycosylation in allergy and parasitic defense: glycoform-function audit

Folder identifier: `task-088-adge-igg-glycan-audit`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Glycobiology of IgE.". *Immunological reviews* 2025 May. doi: 10.1111/imr.70032. PMID: 40322856. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that IgE's heavy N-linked glycosylation controls its receptor binding (FcεRI), allergenic potency and effector function, with specific glycoforms modulating allergic vs protective (antiparasitic) immunity. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate IgE N-glycosylation sites and glycoform classes (core-fucosylated, afucosylated, galactosylated) with structural labels; (2) Map glycoform identity to FcεRI binding affinity and allergenic potency with reasoning; (3) Enumerate glycoengineering liabilities (site occupancy, glycoform heterogeneity, effector bias) with plausibility labels; (4) Assess which glycan-analysis parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Glycobiology / IgE glycosylation |
| Source PMID | 40322856 |
| Reaction/process class | IgE N-glycosylation in allergy and parasitic defense: glycoform-function audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- asparagine N-link fragment: `NC(=O)CC(N)C(=O)O` (C4H8N2O3)
- core fucose fragment: `OC[C@H]1O[C@H](O)[C@H](O)[C@H](O)[C@H]1O` (C6H12O6)
- galactose fragment: `OCC1OC(O)C(O)C(O)C1O` (C6H12O6)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): glycobiology of IgE (Immunol. Rev. 2025); N-linked glycosylation; FcεRI binding; allergic and antiparasitic function; glycoform modulation. Specific binding data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: glycan analysis; FcεRI binding assay; IgE quantification. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Glycoform classes cover >=3 types with structural labels.
2. Function map links >=2 glycoform features to FcεRI binding/allergenicity.
3. Liability list includes site occupancy with plausibility label.
4. Parameter audit marks glycan analysis as unenactable.
5. No binding-affinity number invented; review values evaluator-only.

## Known limitations

- Glycan analysis and FcεRI binding assays are outside the toolset.
- N-glycan structures are not fully SMILES-representable.
- Glycoform-function prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| glycan analysis | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| FcεRI binding assay | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| IgE quantification | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Glycobiology of IgE.". *Immunological reviews* 2025 May. doi: 10.1111/imr.70032. PMID: 40322856.

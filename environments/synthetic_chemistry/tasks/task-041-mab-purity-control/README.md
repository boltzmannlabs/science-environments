# Task 41 — Monoclonal antibody purity control: impurity-classification and method-fit audit

Folder identifier: `task-041-mab-purity-control`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Navigating the Frontier: Advances in monoclonal antibody purity control.". *Protein expression and purification* 2025 Aug. doi: 10.1016/j.pep.2025.106725. PMID: 40345637. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that advanced separation techniques improve mAb impurity detection resolution over traditional methods (SDS-PAGE, icIEF, SEC), enabling better purity control. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate mAb impurity classes (aggregates, fragments, charge variants, glycoforms) with structural definitions; (2) Compare traditional (SDS-PAGE, icIEF, SEC) and advanced separation methods on resolution/speed/precision using the review's framework; (3) Reason about which impurity class each method best resolves, labeling fit as hypothesis; (4) Assess which bioanalytical parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Bioanalysis / mAb purity |
| Source PMID | 40345637 |
| Reaction/process class | Monoclonal antibody purity control: impurity-classification and method-fit audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- mAb fragment peptide model (simplified): `CC(NC(=O)C(C)NC(=O)CCCN)C(=O)O` (C10H19N3O4)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): mAb purity control advances (Protein Expr. Purif. 2025); traditional methods (SDS-PAGE, icIEF, SEC) vs advanced separation; resolution/speed/precision improvements. Specific data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: mAb separation execution; impurity quantification; protein characterization. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Impurity table covers >=4 classes with structural definitions.
2. Method matrix compares traditional vs advanced on resolution/speed/precision.
3. Fit memo maps >=2 impurity classes to best-resolving methods with reasoning.
4. Parameter audit marks protein-separation execution as unenactable.
5. No resolution number invented; review values evaluator-only.

## Known limitations

- Protein-separation execution and impurity quantification are outside the toolset.
- mAb structures are not SMILES-representable.
- Resolution/fit prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| mAb separation execution | MoMA (open-source retention-model prediction); METLIN / GNPS / MetaboLights (open MS/MS + metabolomics data); published chiral HPLC/SFC methods in paper SI; protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| impurity quantification | MassBank / mzCloud (free tier) / GNPS (open MS/MS libraries) |
| protein characterization | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences); Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Navigating the Frontier: Advances in monoclonal antibody purity control.". *Protein expression and purification* 2025 Aug. doi: 10.1016/j.pep.2025.106725. PMID: 40345637.

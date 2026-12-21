# Task 92 — Computer-aided drug discovery for undruggable targets: method-capability audit

Folder identifier: `task-092-undruggable-target-cadd`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Computer-Aided Drug Discovery for Undruggable Targets.". *Chemical reviews* 2025 Jul 9. doi: 10.1021/acs.chemrev.4c00969. PMID: 40423592. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that undruggable targets (highly dynamic structures, lack of defined pockets, conserved active sites, PPI modulation) can be addressed by computer-aided approaches (fragment-based, allosteric, covalent, degrader-based) that reframe 'undruggable' as 'differentially druggable'. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate undruggable-target classes (dynamic/disordered, shallow pockets, PPIs, conserved sites) with structural labels; (2) Map CADD methods (fragment-based, allosteric modulation, covalent docking, molecular-glue/degrader design) to target classes with fit labels; (3) Enumerate method liabilities (scoring-function bias, pocket-detection limits, validation gap) with plausibility labels; (4) Assess which CADD parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Computer-aided drug discovery / undruggable targets |
| Source PMID | 40423592 |
| Reaction/process class | Computer-aided drug discovery for undruggable targets: method-capability audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- covalent warhead fragment: `C=CC(=O)Oc1ccccc1` (C9H8O2)
- molecular glue fragment: `O=C1CNC(=O)C1` (C4H5NO2)
- fragment ligand: `c1ccncc1` (C5H5N)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): computer-aided drug discovery for undruggable targets (Chem. Rev. 2025); dynamic structures, shallow pockets, PPIs, conserved sites; fragment-based, allosteric, covalent, degrader approaches. Specific validation data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: molecular docking; binding validation; structure determination. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Target classes cover >=4 types with structural labels.
2. Method map links >=3 CADD methods to target classes.
3. Liability list includes scoring-function bias with plausibility label.
4. Parameter audit marks docking/validation as unenactable.
5. No binding number invented; review values evaluator-only.

## Known limitations

- Docking and validation experiments are outside the toolset.
- Protein structures and PPI surfaces are not SMILES-representable.
- Undruggability prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| molecular docking | AutoDock Vina / Smina (open docking); RDKit + scikit-learn (open cheminformatics); ChEMBL (open bioactivity data); PDB (structures); Zenodo (open model checkpoints) |
| binding validation | protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| structure determination | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Computer-Aided Drug Discovery for Undruggable Targets.". *Chemical reviews* 2025 Jul 9. doi: 10.1021/acs.chemrev.4c00969. PMID: 40423592.

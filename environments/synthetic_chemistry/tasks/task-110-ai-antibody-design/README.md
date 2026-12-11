# Task 110 — AI-driven computational antibody design: generative-model capability and validation audit

Folder identifier: `task-110-ai-antibody-design`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Artificial intelligence-driven computational methods for antibody design and optimization.". *mAbs* 2025 Dec. doi: 10.1080/19420862.2025.2528902. PMID: 40677216. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that AI generative methods for protein sequence and structure (scaffold generation, binder design for a target motif) can revolutionize antibody drug discovery, reducing time and cost relative to conventional immunization and screening. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate AI antibody-design method classes (generative sequence design, structure-conditioned binder generation, affinity maturation, developability filtering) with capability labels; (2) Map method class to design-stage outcomes (hit discovery, affinity, developability) with reasoning; (3) Enumerate design liabilities (immunogenicity prediction, expression liability, wet-lab validation gap) with plausibility labels; (4) Assess which antibody-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | AI drug discovery / antibody design |
| Source PMID | 40677216 |
| Reaction/process class | AI-driven computational antibody design: generative-model capability and validation audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- glycine fragment: `NCC(=O)O` (C2H5NO2)
- phenylalanine fragment: `NC(Cc1ccccc1)C(=O)O` (C9H11NO2)
- asparagine fragment: `NC(=O)CC(N)C(=O)O` (C4H8N2O3)
- aggregation-prone motif fragment: `c1ccc2[nH]ccc2c1` (C8H7N)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): AI-driven computational antibody design (mAbs 2025); generative protein sequence/structure methods; scaffold and binder generation; reduced time and cost in drug discovery. Specific validation data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: AI model training; wet-lab validation; immunogenicity assay. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Method classes cover >=4 types with capability labels.
2. Map links >=2 method classes to design-stage outcomes.
3. Liability list includes immunogenicity prediction with plausibility label.
4. Parameter audit marks wet-lab validation as unenactable.
5. No affinity number invented; review values evaluator-only.

## Known limitations

- AI model training and wet-lab validation are outside the toolset.
- Antibody structures are not SMILES-representable.
- Affinity maturation prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| AI model training | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| wet-lab validation | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| immunogenicity assay | protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Artificial intelligence-driven computational methods for antibody design and optimization.". *mAbs* 2025 Dec. doi: 10.1080/19420862.2025.2528902. PMID: 40677216.

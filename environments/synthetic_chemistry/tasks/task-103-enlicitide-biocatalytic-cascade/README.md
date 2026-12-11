# Task 103 — Biocatalytic cascade manufacture of macrocyclic peptide enlicitide: cascade-design audit

Folder identifier: `task-103-enlicitide-biocatalytic-cascade`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Biocatalytic cascades enable manufacture of the macrocyclic peptide enlicitide.". *Science (New York, N.Y.)* 2026 May 7. doi: 10.1126/science.aed8713. PMID: 42096573. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that biocatalytic cascades enable the manufacture of the macrocyclic peptide enlicitide (oral PCSK9 inhibitor for atherosclerotic cardiovascular disease) at scales and selectivities unattainable by chemical synthesis, unlocking orally administered therapies for historically injectable-only targets. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the enlicitide macrocyclic peptide target and its oral-therapeutic significance; (2) Trace the biocatalytic cascade design (enzyme sequence, macrocyclization step, chemoselectivity) and compare with chemical synthesis; (3) Enumerate cascade liabilities (enzyme availability, cascade compatibility, macrocyclization efficiency) with plausibility labels; (4) Assess which biocatalytic-manufacturing parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Peptide manufacturing / biocatalysis |
| Source PMID | 42096573 |
| Reaction/process class | Biocatalytic cascade manufacture of macrocyclic peptide enlicitide: cascade-design audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- amino acid fragment (alanine): `CC(N)C(=O)O` (C3H7NO2)
- macrocyclization precursor fragment: `NC(=O)CCCCC(=O)O` (C6H11NO3)
- cofactor fragment (nicotinamide): `NC(=O)c1cccnc1` (C6H6N2O)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): biocatalytic cascade manufacture of enlicitide (Science 2026); oral PCSK9 inhibitor; atherosclerotic cardiovascular disease; macrocyclic peptide; biocatalytic vs chemical synthesis. Specific yield/scale data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: biocatalytic cascade execution; macrocyclization testing; purification. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Target documented (macrocyclic peptide, oral PCSK9 inhibitor).
2. Cascade memo explains enzyme-sequence and macrocyclization logic.
3. Liability list includes macrocyclization efficiency with plausibility label.
4. Parameter audit marks biocatalysis execution as unenactable.
5. No yield number invented; paper values evaluator-only.

## Known limitations

- Biocatalytic cascade execution is outside the toolset.
- Enzyme structures and cascade compatibility are not tool-representable.
- Macrocyclization efficiency prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| biocatalytic cascade execution | protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| macrocyclization testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| purification | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Biocatalytic cascades enable manufacture of the macrocyclic peptide enlicitide.". *Science (New York, N.Y.)* 2026 May 7. doi: 10.1126/science.aed8713. PMID: 42096573.

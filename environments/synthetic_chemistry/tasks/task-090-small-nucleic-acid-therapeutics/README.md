# Task 90 — Small nucleic acid therapeutics: delivery and chemical-modification landscape audit

Folder identifier: `task-090-small-nucleic-acid-therapeutics`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Landscape of small nucleic acid therapeutics: moving from the bench to the clinic as next-generation medicines.". *Signal transduction and targeted therapy* 2025 Mar 10. doi: 10.1038/s41392-024-02112-8. PMID: 40059188. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that small nucleic acid therapeutics (siRNA, antisense, aptamers, mRNA) achieve long-lasting or curative gene modulation through chemical modification and delivery advances that overcome instability and tissue-targeting barriers. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate small nucleic acid therapeutic classes (siRNA, ASO, aptamer, mRNA/saRNA) with mechanism labels; (2) Map chemical-modification and delivery strategies (LNP, GalNAc, stability modifications) to therapeutic outcomes; (3) Enumerate delivery liabilities (endosomal escape, tissue targeting, immunogenicity) with plausibility labels; (4) Assess which nucleic-acid-development parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Nucleic acid therapeutics |
| Source PMID | 40059188 |
| Reaction/process class | Small nucleic acid therapeutics: delivery and chemical-modification landscape audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- nucleotide fragment: `Nc1nc2ncn(C3OC(CO)C(O)C3O)c2c(=O)[nH]1` (C10H13N5O5)
- ionizable lipid fragment: `CCOCCNCC(C)C` (C8H19NO)
- GalNAc fragment analog: `NC1OC(O)C(O)C(O)C1O` (C5H11NO5)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): small nucleic acid therapeutics landscape (Signal Transduct. Target. Ther. 2025); siRNA/ASO/aptamer/mRNA; gene editing; delivery and modification advances. Specific efficacy data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: oligonucleotide synthesis; delivery testing; gene-silencing assay. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Therapeutic classes cover >=4 types with mechanism labels.
2. Map links >=2 modification/delivery strategies to outcomes.
3. Liability list includes endosomal escape with plausibility label.
4. Parameter audit marks oligonucleotide synthesis as unenactable.
5. No efficacy number invented; review values evaluator-only.

## Known limitations

- Oligonucleotide synthesis and delivery testing are outside the toolset.
- Full nucleic acid sequences are not SMILES-representable.
- Delivery-tropism prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| oligonucleotide synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| delivery testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| gene-silencing assay | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Landscape of small nucleic acid therapeutics: moving from the bench to the clinic as next-generation medicines.". *Signal transduction and targeted therapy* 2025 Mar 10. doi: 10.1038/s41392-024-02112-8. PMID: 40059188.

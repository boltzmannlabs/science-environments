# Task 39 — Peroxygenase-catalysed C–H oxyfunctionalisation: site-selectivity and green-chemistry audit

Folder identifier: `task-039-perxygenase-ch-hydroxylation`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Peroxygenase-catalysed oxyfunctionalisation reactions.". *Methods in enzymology* 2025. doi: 10.1016/bs.mie.2025.01.041. PMID: 40288850. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that heme-thiolate peroxygenases selectively hydroxylate non-activated C–H bonds under green conditions, offering a sustainable alternative to metal-catalyzed oxidation. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of a hydroxylation substrate (unactivated C–H model) and product; (2) Compare peroxygenase site-selectivity (hydroxylation vs P450 monooxygenation) using the review's framework; (3) Enumerate green-chemistry advantages (H2O2 as oxidant, ambient conditions) and limitations (enzyme stability, substrate scope); (4) Assess which biocatalytic parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Biocatalysis / oxyfunctionalisation |
| Source PMID | 40288850 |
| Reaction/process class | Peroxygenase-catalysed C–H oxyfunctionalisation: site-selectivity and green-chemistry audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- cyclohexane (unactivated C-H model): `C1CCCCC1` (C6H12)
- cyclohexanol (hydroxylation product): `OC1CCCCC1` (C6H12O)
- hydrogen peroxide (oxidant): `OO` (H2O2)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): peroxygenases as heme-thiolate enzymes for selective oxyfunctionalisation of non-activated C–H bonds (Methods Enzymol. 2025); H2O2 as oxidant; contrast with P450 monooxygenases; green-chemistry potential. Specific data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: enzyme engineering; oxyfunctionalisation assay; site-selectivity measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Substrate and hydroxylated product canonicalize.
2. Selectivity memo contrasts peroxygenase vs P450 mechanisms.
3. Green list includes H2O2 oxidant and ambient conditions with limitations noted.
4. Parameter audit marks enzyme engineering/assay as unenactable.
5. No selectivity number invented; review values evaluator-only.

## Known limitations

- Enzyme variants and oxyfunctionalisation assays are outside the toolset.
- Site-selectivity prediction is not supported by current tools.
- Enzyme structures are not SMILES-representable.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| enzyme engineering | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences); Rosetta (academic free); FoldX / ESM-IF (open protein design); BRENDA / UniProt (enzyme data) |
| oxyfunctionalisation assay | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences) |
| site-selectivity measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Peroxygenase-catalysed oxyfunctionalisation reactions.". *Methods in enzymology* 2025. doi: 10.1016/bs.mie.2025.01.041. PMID: 40288850.

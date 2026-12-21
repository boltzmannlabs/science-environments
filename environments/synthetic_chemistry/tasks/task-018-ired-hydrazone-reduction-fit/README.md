# Task 18 — Engineered imine reductase for hydrazone reduction: substrate-fit and stereoelectronic audit

Folder identifier: `task-018-ired-hydrazone-reduction-fit`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Engineered Biocatalyst for Enantioselective Hydrazone Reduction.". *Angewandte Chemie (International ed. in English)* 2025 Jun 24. doi: 10.1002/anie.202424350. PMID: 40244857. PMCID: PMC12184316. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that directed evolution of an imine reductase (NNK randomization of 22 active-site positions) can furnish a biocatalyst that reduces C=N bonds of drug-relevant hydrazones enantioselectively, replacing safety-critical hydrazine hydrate chemistry. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of hydrazone substrates and chiral hydrazine/amine products; (2) Audit which of the supplied substrates fall inside the engineered biocatalyst's demonstrated substrate scope versus outside it; (3) Enumerate the plausible impurities/byproducts of hydrazone reduction (e.g. over-reduction, hydrolysis to carbonyl + hydrazine fragments) and rank them by mechanistic plausibility; (4) Compare the model's predicted enantioselectivity directionality with the paper-reported ee classes, labeling everything as prediction vs literature. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Biocatalysis / enzyme engineering |
| Source PMID | 40244857 |
| Reaction/process class | Engineered imine reductase for hydrazone reduction: substrate-fit and stereoelectronic audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- protected benzhydrazone: `O=C(NN=Cc1ccccc1)OCc1ccccc1` (C15H14N2O2)
- chiral hydrazine product: `NNC(N)Cc1ccccc1` (C8H13N3)
- benzaldehyde: `O=Cc1ccccc1` (C7H6O)
- acetophenone hydrazone: `CC(=NN)c1ccccc1` (C8H10N2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): 22 active-site positions randomized with NNK degenerate codons; >2000 variants arrayed in 96-well plates; evaluated as clarified cell lysate with a UPLC assay monitoring conversion; IRED from Myxococcus stipitatus used as starting point; hydrazine hydrate chemistry flagged for safety concerns. Conversion/ee tables held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)
- Boltzmann `impurity_prediction` (reactants + validated product)

Not executable with available tools: directed evolution / NNK library screening; UPLC conversion assay; enzyme variant handling. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Run `impurity_prediction` per the tool note above; record job identifiers and outputs verbatim.
6. Freeze all tool outputs with provenance BEFORE any literature comparison.
7. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
8. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. All substrate/product structures canonicalize; formulas recorded.
2. Scope audit distinguishes in-scope (demonstrated) from out-of-scope substrates explicitly.
3. Impurity list includes hydrolysis and over-reduction classes; each labeled mechanistic-plausible or not.
4. Enantioselectivity claims are framed as model predictions; paper ee values are evaluator-only references.
5. Explicit disclosure that enzyme engineering and assay execution are not enactable with the toolset.

## Known limitations

- Enzyme variants, NNK libraries and UPLC assays are outside the toolset; no enzyme data can be enacted.
- Hydrazone tautomerism complicates a single canonical SMILES; both tautomers must be documented.
- ee predictions from small-molecule tools are not justified; any ee number must be labeled as an unsupported guess.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| directed evolution / NNK library screening | ORCA (free DFT); xtb / GFN2-xTB (free semiempirical); Materials Project / OQMD / AFLOW (open DFT databases) |
| UPLC conversion assay | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences) |
| enzyme variant handling | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Engineered Biocatalyst for Enantioselective Hydrazone Reduction.". *Angewandte Chemie (International ed. in English)* 2025 Jun 24. doi: 10.1002/anie.202424350. PMID: 40244857. PMCID: PMC12184316.

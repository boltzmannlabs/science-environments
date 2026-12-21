# Task 28 — Asymmetric hydrogen atom transfer with engineered cysteine: catalyst-design reasoning

Folder identifier: `task-028-asymmetric-hat-cysteine`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Asymmetric Hydrogen Atom Transfer.". *ACS catalysis* 2026 Jan 16. doi: 10.1021/acscatal.5c07862. PMID: 41561428. PMCID: PMC12813981. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that a beta-methyl substituent on the catalytic cysteine residue enhances enantioselectivity by conformational restriction of the thiol, and that Hantzsch ester/amine reductant optimization suppresses racemic background HAT. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the radical precursor and the asymmetric HAT product; (2) Reason about how reductant choice (Hantzsch ester vs amine) affects background racemization, comparing with the paper's optimization; (3) Enumerate the beta-methyl conformational-restriction hypothesis and label it as a design hypothesis, not an established fact; (4) Determine which enzyme-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Enzymatic/asymmetric radical |
| Source PMID | 41561428 |
| Reaction/process class | Asymmetric hydrogen atom transfer with engineered cysteine: catalyst-design reasoning |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- Hantzsch ester (diethyl): `CCOC(=O)C1=C(C)NC(C(C)(C)c2ccccc2)=C(C(=O)OCC)C1` (C21H27NO4)
- radical precursor (alpha-bromo carbonyl model): `CC(=O)C(C)(Br)c1ccccc1` (C10H11BrO)
- asymmetric HAT product model: `CC(=O)C(C)c1ccccc1` (C10H12O)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): optimization of Hantzsch esters and amines to achieve efficient turnover while suppressing racemic background HAT; beta-methyl substituent on catalytic cysteine enhanced enantioselectivity via conformational restriction. Exact ee/optimization tables held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: enzyme-variant engineering; Hantzsch ester reductant screening; enantioselectivity measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Precursor, product and Hantzsch ester canonicalize.
2. Memo distinguishes catalytic (enantioselective) from background (racemic) pathways.
3. Design hypothesis (beta-methyl restriction) labeled as paper-reported hypothesis.
4. Parameter audit marks enzyme variants and Hantzsch equivalents as unenactable.
5. No ee values invented; paper values evaluator-only.

## Known limitations

- Engineered cysteine variants and Hantzsch ester stoichiometry are not tool-representable.
- Enantioselectivity is not predictable with current tools; any ee claim is unsupported.
- Radical intermediates and HAT transition states cannot be modeled by the toolset.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| enzyme-variant engineering | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences) |
| Hantzsch ester reductant screening | ORCA (free DFT); xtb / GFN2-xTB (free semiempirical); Materials Project / OQMD / AFLOW (open DFT databases) |
| enantioselectivity measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Asymmetric Hydrogen Atom Transfer.". *ACS catalysis* 2026 Jan 16. doi: 10.1021/acscatal.5c07862. PMID: 41561428. PMCID: PMC12813981.

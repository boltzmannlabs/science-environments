# Task 26 — Catalytic enantioselective 1,4-diboration of 1,2-dihydropyridines: stereochemical-outcome audit

Folder identifier: `task-026-enantioselective-diboration-scope`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Catalytic Enantioselective Diboration of 1,2-Dihydropyridines.". *Angewandte Chemie (International ed. in English)* 2025 Sep 8. doi: 10.1002/anie.202511813. PMID: 40739855. PMCID: PMC12935068. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that copper/phosphine-catalyzed 1,4-diboration of 1,2-dihydropyridines delivers enantioenriched allyldiboronate products with broad N-protection tolerance, enabling downstream stereodefined functionalization. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the dihydropyridine substrates and diboronate products (two Bpin groups, 1,4-relationship); (2) Audit the N-protection variability (Bn, protecting groups) against the paper's substrate-scope figure; (3) Enumerate plausible stereochemical outcomes (enantioenriched vs racemic background) and label the sources of erosion; (4) Determine which aspects (chiral ligand identity, ee) are tool-representable versus requiring experimental stereochemical data. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Asymmetric catalysis |
| Source PMID | 40739855 |
| Reaction/process class | Catalytic enantioselective 1,4-diboration of 1,2-dihydropyridines: stereochemical-outcome audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- 1,2-dihydropyridine (N-benzyl model): `C1=CCN(Cc2ccccc2)C(c2ccccc2)=C1` (C18H17N)
- 1,4-bis(boronate) product analog: `OB(O)C1=CC=C(B(O)O)CC1` (C6H10B2O4)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): 1,4-allyldiboron products in good yield across substrates; product can be isolated/purified but is unstable on silica gel (diminished yield); different N-protecting groups tolerated (Figure 2); catalytic enantioselective protocol. Exact yields/ee held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: chiral ligand screening; enantioselectivity measurement; diboron reagent handling. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Dihydropyridine and diboronate product canonicalize; boron counts recorded.
2. Scope audit distinguishes demonstrated N-protection classes from untested ones.
3. Stereochemical list names background-racemic pathway and catalyst-controlled pathway separately.
4. Explicit statement that chiral-ligand effects cannot be enacted or predicted with the toolset.
5. No ee values invented; paper values evaluator-only.

## Known limitations

- Bpin reagents and chiral Cu/phosphine catalysts are not tool-representable.
- Enantioselectivity is not predictable with current small-molecule tools; any ee claim is unsupported.
- Silica-gel instability of diboronates is an experimental fact tools cannot model.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| chiral ligand screening | ORCA (free DFT); xtb / GFN2-xTB (free semiempirical); Materials Project / OQMD / AFLOW (open DFT databases); pyDOE3 / pyDOE2 (open DoE design); Molport (free reaction/similarity search); published condition tables in paper SI |
| enantioselectivity measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| diboron reagent handling | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Catalytic Enantioselective Diboration of 1,2-Dihydropyridines.". *Angewandte Chemie (International ed. in English)* 2025 Sep 8. doi: 10.1002/anie.202511813. PMID: 40739855. PMCID: PMC12935068.

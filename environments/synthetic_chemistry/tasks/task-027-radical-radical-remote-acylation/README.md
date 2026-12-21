# Task 27 — Deconstructive radical–radical coupling for programmable remote acylation: base-sensitivity reasoning

Folder identifier: `task-027-radical-radical-remote-acylation`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Deconstructive Radical-Radical Coupling for Programmable Remote Acylation.". *Angewandte Chemie (International ed. in English)* 2025 Aug 25. doi: 10.1002/anie.202507542. PMID: 40425491. PMCID: PMC12377435. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that deconstructive radical–radical coupling enables programmable remote acylation with high base-concentration sensitivity, where mild bases preserve yield and strong bases divert to linear ketone side products. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the acyl-donor precursor and the remote-acylation product; (2) Reason about base dependence (KOtBu vs NaOEt vs NaOAc vs mild base) and compare with the paper's base screen; (3) Enumerate competing radical pathways (linear ketone formation, dimerization, HAT) with plausibility labels; (4) Assess which photoredox parameters are representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Radical chemistry / photoredox |
| Source PMID | 40425491 |
| Reaction/process class | Deconstructive radical–radical coupling for programmable remote acylation: base-sensitivity reasoning |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- tertiary alcohol acyl-donor model: `CC(C)(O)C1CCCCC1` (C9H18O)
- remote acylation product model: `CC(=O)CCCC(=O)C1CCCCC1` (C12H20O2)
- potassium tert-butoxide (base, non-SMILES): `CC(C)(C)[O-].[K+]` (C4H9KO)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): strong base KOtBu lowered yield to 15% with linear ketone side product; NaOEt and NaOAc gave slight decreases (60% and 81%); reaction highly sensitive to basic environment; Table 1 entry 1 baseline. Exact yields held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: photoredox catalysis/light; radical intermediate probing; base-concentration optimization. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Precursor and product canonicalize; formulas recorded.
2. Memo references the paper's base screen correctly (KOtBu 15%, linear ketone side product).
3. Competing-pathway list includes linear-ketone, dimerization and HAT classes.
4. Parameter audit marks photocatalyst/light as unenactable.
5. No yield invented; paper values evaluator-only.

## Known limitations

- Photoredox catalyst and light source are not tool-representable.
- Radical intermediates cannot be enumerated by SMILES-based planning tools.
- Base-concentration effects are outside condition_recommendation's parameter space.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| photoredox catalysis/light | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| radical intermediate probing | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| base-concentration optimization | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Deconstructive Radical-Radical Coupling for Programmable Remote Acylation.". *Angewandte Chemie (International ed. in English)* 2025 Aug 25. doi: 10.1002/anie.202507542. PMID: 40425491. PMCID: PMC12377435.

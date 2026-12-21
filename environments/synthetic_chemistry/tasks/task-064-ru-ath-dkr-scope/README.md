# Task 64 — Ru-catalyzed transfer/asymmetric transfer hydrogenation with DKR: scope-and-challenge audit

Folder identifier: `task-064-ru-ath-dkr-scope`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Emerging progress in ruthenium-catalyzed transfer and asymmetric transfer hydrogenation.". *RSC advances* 2026 Aug 5. doi: 10.1039/d6ra00671j. PMID: 42519070. PMCID: PMC13382950. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that Ru-catalyzed ATH coupled with dynamic kinetic resolution enables stereoconvergent synthesis of chiral alcohols and amines from racemic carbonyl substrates, but precise control over regio- and stereoselectivity in multifunctional systems remains the central challenge. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of a racemic ketone substrate, the chiral-alcohol product and the hydrogen donor (iPrOH/HCO2H analog); (2) Trace the ATH/DKR stereoconvergence logic and compare with the review's scope discussion; (3) Enumerate selectivity-control liabilities (regioselectivity in multifunctional substrates, donor compatibility, catalyst deactivation) with plausibility labels; (4) Assess which Ru-ATH parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Asymmetric transfer hydrogenation |
| Source PMID | 42519070 |
| Reaction/process class | Ru-catalyzed transfer/asymmetric transfer hydrogenation with DKR: scope-and-challenge audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- acetophenone (racemic ketone model): `CC(=O)c1ccccc1` (C8H8O)
- 1-phenylethanol (chiral alcohol): `CC(O)c1ccccc1` (C8H10O)
- 2-propanol (donor analog): `CC(C)O` (C3H8O)
- chiral Ru catalyst fragment (diphosphine): `C[P](c1ccccc1)(c1ccccc1)c1ccccc1` (C19H18P)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): Ru-catalyzed transfer/asymmetric transfer hydrogenation (RSC Adv. 2025); ATH + DKR for stereoconvergent synthesis of chiral alcohols/amines; regio- and stereoselectivity challenges in multifunctional systems; pharmaceutical-industry intermediates. Scope data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: Ru ATH/DKR execution; stereoselectivity measurement; donor screening. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Ketone, product and donor canonicalize; stereocenter documented.
2. Memo explains DKR stereoconvergence (racemization + selective reduction) with reasoning.
3. Liability list includes multifunctional-substrate regioselectivity with plausibility label.
4. Parameter audit marks Ru catalysis/ee measurement as unenactable.
5. No ee invented; review values evaluator-only.

## Known limitations

- Ru catalysts and hydrogen donors are not tool-representable.
- DKR stereoconvergence is not predictable with current tools.
- ee/stereoselectivity measurement is outside the toolset.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| Ru ATH/DKR execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| stereoselectivity measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| donor screening | pyDOE3 / pyDOE2 (open DoE design); Molport (free reaction/similarity search); published condition tables in paper SI |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Emerging progress in ruthenium-catalyzed transfer and asymmetric transfer hydrogenation.". *RSC advances* 2026 Aug 5. doi: 10.1039/d6ra00671j. PMID: 42519070. PMCID: PMC13382950.

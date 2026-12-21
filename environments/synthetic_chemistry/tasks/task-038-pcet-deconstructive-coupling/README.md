# Task 38 — PCET-mediated deconstructive cross-coupling of aliphatic alcohols: bond-selectivity reasoning

Folder identifier: `task-038-pcet-deconstructive-coupling`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"PCET-mediated deconstructive cross-coupling of aliphatic alcohols.". *Chemical science* 2025 May 7. doi: 10.1039/d5sc00737b. PMID: 40181817. PMCID: PMC11962747. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that proton-coupled electron transfer (PCET) enables deconstructive cross-coupling of aliphatic alcohols by selective C–C bond cleavage, generating radical fragments for coupling. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the alcohol substrate and the deconstructive coupling product; (2) Reason about which C–C bond is selectively cleaved and why (radical stability, PCET thermodynamics); (3) Enumerate competing cleavage/coupling pathways with plausibility labels; (4) Assess which PCET/photoredox parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Radical / photoredox |
| Source PMID | 40181817 |
| Reaction/process class | PCET-mediated deconstructive cross-coupling of aliphatic alcohols: bond-selectivity reasoning |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- tertiary alcohol substrate model: `CC(C)(O)C1CCCCC1` (C9H18O)
- deconstructive coupling product model: `CC(=O)C1CCCCC1` (C8H14O)
- benzylic alcohol model: `CC(O)c1ccccc1` (C8H10O)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): PCET-mediated deconstructive cross-coupling of aliphatic alcohols (Chem. Sci. 2025); selective C–C cleavage via PCET; radical fragment coupling; bond-selectivity rationale. Specific selectivity/yield data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: PCET catalysis/photoredox; radical intermediate probing; bond-selectivity measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Alcohol and product canonicalize; formulas recorded.
2. Selectivity memo identifies the cleaved bond with radical-stability reasoning.
3. Competing list includes alternative cleavage and dimerization with plausibility labels.
4. Parameter audit marks PCET/photoredox as unenactable.
5. No yield invented; paper values evaluator-only.

## Known limitations

- PCET catalysts and photoredox conditions are not tool-representable.
- Radical intermediates cannot be enumerated by SMILES-based tools.
- Deconstructive (bond-cleaving) chemistry is underrepresented in forward-prediction data.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| PCET catalysis/photoredox | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| radical intermediate probing | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| bond-selectivity measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"PCET-mediated deconstructive cross-coupling of aliphatic alcohols.". *Chemical science* 2025 May 7. doi: 10.1039/d5sc00737b. PMID: 40181817. PMCID: PMC11962747.

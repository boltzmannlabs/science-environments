# Task 47 — Electrolyte-controlled regiodivergent continuous-flow electroselenocyclisations: regiodivergence audit

Folder identifier: `task-047-flow-electroselenocyclization`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Electrolyte-Controlled Regiodivergent Continuous Flow Electroselenocyclisations.". *Angewandte Chemie (International ed. in English)* 2025 Sep 15. doi: 10.1002/anie.202509811. PMID: 40755168. PMCID: PMC12435410. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that electrolyte identity controls the regiochemical outcome of continuous-flow electroselenocyclisations (selenium cyclization onto alkynes/alkenes), enabling regiodivergent product access in a single flow platform. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the selenylated substrate and the two regiodivergent cyclic products; (2) Reason about how electrolyte identity steers the regiochemistry, comparing with the paper's regiodivergent pairs; (3) Enumerate competing cyclization modes (5-exo vs 6-endo, defunctionalization) with plausibility labels; (4) Assess which flow-electrochemistry parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Flow electrochemistry |
| Source PMID | 40755168 |
| Reaction/process class | Electrolyte-controlled regiodivergent continuous-flow electroselenocyclisations: regiodivergence audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- selenylated alkyne substrate analog: `C#CCCN[Se]c1ccccc1` (C10H11NSe)
- selenocyclic product (5-exo analog): `c1ccc2c(c1)Nc1ccccc1[Se]2` (C12H9NSe)
- diphenyl diselenide (Se source): `c1ccc([Se][Se]c2ccccc2)cc1` (C12H10Se2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): electrolyte-controlled regiodivergent continuous-flow electroselenocyclisations (Angew. Chem. 2025); single flow platform for regiodivergent products; electrolyte screen. Exact ratios held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: flow electrolysis operation; electrolyte screening; selenocyclization control. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Substrate and both products canonicalize; regiochemical difference documented.
2. Regiodivergence memo ties electrolyte identity to product ratio with reasoning.
3. Competing list includes 5-exo/6-endo classes with plausibility labels.
4. Parameter audit marks flow-electrolysis as unenactable.
5. No yield/ratio invented; paper values evaluator-only.

## Known limitations

- Electrolyte identity and flow-electrolysis conditions are not tool-representable.
- Selenium electrophile intermediates cannot be enumerated by SMILES-based tools.
- Regiochemical control prediction is not supported by current tools.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| flow electrolysis operation | DWSIM (open-source process simulator); OpenFOAM (open CFD); pyDOE3 (open DoE); published reactor designs/electrochemical profiles in paper SI; protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| electrolyte screening | pyDOE3 / pyDOE2 (open DoE design); Molport (free reaction/similarity search); published condition tables in paper SI |
| selenocyclization control | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Electrolyte-Controlled Regiodivergent Continuous Flow Electroselenocyclisations.". *Angewandte Chemie (International ed. in English)* 2025 Sep 15. doi: 10.1002/anie.202509811. PMID: 40755168. PMCID: PMC12435410.

# Task 04 — Workflow design

**Phase status:** **Completed (designed and executed)**

## Planned workflow

| Stage | Method | Inputs |
|---|---|---|
| Input validation | RDKit 2025.09.6 | three supplied structures |
| Retrosynthesis | `retrosynthesis` job `6b053cb3a…` | target SMILES |
| Forward prediction | `forward_reaction` job `6b053cb88…` | reactant SMILES, empty intermediates |
| Side products | `impurity_prediction` job `6b0540db…` | reactants + validated product |
| Conditions | `condition_recommendation` jobs (3 fail, 1 succeed) | reactants + product |
| Order sensitivity | `condition_recommendation` reversed order | reversed reactants |
| External conditions | Parrot USPTO-Condition weights | `reactants>>product` |
| Literature review | documentary | general Pd-NHC Suzuki papers |
| Pd-NHC design | local `reaction-optimize`, BayBE v1 | explicit condition_space |
| Loading-aware yield | local `reaction-optimize --yield-model` | loading in equivalents |
| Persistent campaign | `campaign_cli create/next` | loading-aware campaign JSON |

## Tools and methods planned

- Internal Boltzmann platform: retrosynthesis, forward_reaction, impurity_prediction, condition_recommendation
- External open source: Parrot (USPTO-Condition), not Reaxys (license-gated)
- Local: RDKit, reaction_optimizer_tool (BayBE v1), campaign_cli

## Parameters / configuration

- `top_k_routes: 5`, `top_k_conditions: 10`, `blind_mode: true`
- Loading encoded as 0.5/2/5 mol% in equivalents
- 14 tool calls recorded

## Explicit acceptance criteria

1. One correct top-ranked product, RDKit canonical match to target.
2. Up to 5 ranked routes with precursor identities and compatibility flags.
3. Up to 10 conditions with original numeric fields.
4. Up to 3 Pd-NHC catalyst candidates (literature-supported).
5. Side-product candidates with native score semantics.
6. Rank candidates where numerical evidence exists.
7. Attempt loading optimization; report reduction and retention only if computable.
8. Freeze outputs before literature comparison.

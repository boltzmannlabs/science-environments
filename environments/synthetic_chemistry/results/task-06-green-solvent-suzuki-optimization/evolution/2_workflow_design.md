# Task 06 — Workflow design

**Phase status:** **Completed (designed and executed)**

## Planned workflow

| Stage | Method | Inputs |
|---|---|---|
| Input validation | RDKit | reactants, product, solvent/DES components, impurity candidates |
| Retrosynthesis | `retrosynthesis` job `6b05593a…` | target product only |
| Forward prediction | `forward_reaction` job `6b058889…` | two reactants; target withheld |
| Conditions | `condition_recommendation` jobs (failed, then retry) | reactants + product |
| Impurities | `impurity_prediction` job `6b058ae6…` | reactants + product |
| Condition-space design | local `reaction-optimize`, BayBE v1 + frozen ReactionT5 | explicit 480-candidate grid |
| Literature comparison | verified ChemistryOpen 2025 paper Table 1/2 | post-hoc, after freeze |
| E-factor scenario | declared reaction-charge boundary | stoichiometry, 75% isolated, recovery sweep |

## Tools and methods planned

- Internal Boltzmann platform: retrosynthesis, forward_reaction, condition_recommendation, impurity_prediction
- External local: reaction_optimizer_tool (BayBE v1), campaign_cli
- External public: Salami et al. 2025 ChemistryOpen (verified)

## Parameters / configuration

- 480-candidate grid; 12-run diverse batch
- DES ratios 1:2/1:4/1:8; all green + conventional media
- `blind_mode: true`, `hazard_standard: ICH Q3C`, `exclude_classes: [1,2]`

## Explicit acceptance criteria

1. Validate structures; report exact SMILES-string matches.
2. Rank all media by comparable predicted yields.
3. MAE ≤15 pp on matched rows.
4. Exclude ICH Q3C Class 1–2 components.
5. Green predicted yield ≥ conventional −5 pp.
6. Impurity changes with directions/uncertainty.
7. E-factor with declared mass boundary.
8. Freeze before literature comparison.

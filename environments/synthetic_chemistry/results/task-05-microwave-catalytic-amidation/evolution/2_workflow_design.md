# Task 05 — Workflow design

**Phase status:** **Completed (designed and executed)**

## Planned workflow

| Stage | Method | Inputs |
|---|---|---|
| Input validation | RDKit | three supplied structures |
| Conditions | `condition_recommendation` job `6b05bcdf…` | reactants + product |
| Constraint audit | local review | 10 tool-returned conditions |
| Literature comparison | PubMed/E-utilities + PMC full text + Crossref | verified L1–L5 sources |
| Catalytic design | local `reaction-optimize`, BayBE v1 | explicit condition space |
| Persistent campaign | `campaign_cli` | catalytic campaign JSON |
| Prior-yield seeding | earlier predicted yields as `excluded`, QC-flagged | 10 prior predictions |

## Tools and methods planned

- Internal: `condition_recommendation`
- External local: `reaction-optimize` (BayBE v1), `campaign_cli`
- External public: PubMed/PMC/Crossref literature

## Parameters / configuration

- `top_k_conditions: 10`, `blind_mode: true`, `input_mode: illustrative`
- 10 tool conditions; 192 catalytic candidates; 8 diverse designs
- Prior yields seeded as excluded/QC-flagged priors (never as reviews)

## Explicit acceptance criteria

1. Ten conditions with original numeric fields; missing fields null.
2. Catalytic constraint enforced; reagent-only proposals flagged non-compliant.
3. Microwave time/temperature reported where available.
4. Up to three solvent candidates; no ranking from incompatible rows.
5. Side products as hypotheses only.
6. Rank candidates only where comparable numerical evidence exists.
7. Catalytic design campaign; report Bayesian fitting only if ≥4 reviewed measurements.
8. Freeze outputs with provenance before literature comparison.

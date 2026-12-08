# Task 23 — Continuous-flow aromatic nitration: hazard-aware condition planning

Folder identifier: `task-23-flow-nitration-hazard`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Aromatic nitration is exothermic and runaway-prone; batch scale-up hazards motivate flow, but planning must separate tool-available chemistry from unenacted safety engineering.

## Main hypothesis

Condition tools can propose workable nitrating systems, while hazard reasoning (dosing rate, heat removal, residence time) must be agent-authored and clearly labeled unenacted.

## Task objective

1. Run condition_recommendation for a designated nitration
2. Design a flow protocol skeleton (reagent ratio, residence-time class, temperature class)
3. Write a hazard analysis (exotherm, gas evolution, NOx)
4. Separate enacted vs unenacted elements explicitly

## Input specification

- Aromatic substrate SMILES (supplied)
- Flow-design template
- Hazard-checklist template

## Expected outcomes

- Condition recommendations
- Flow protocol skeleton
- Hazard analysis memo with enacted/unenacted split

## Measurable evaluation criteria

1. Condition run recorded with doc ID
2. Protocol skeleton names concentration class and dosing strategy
3. Hazard memo covers runaway, gas evolution, and quench
4. Enacted/unenacted split explicit

## Tool mapping

condition_recommendation (AVAILABLE), RDKit (AVAILABLE), literature retrieval (AVAILABLE); reactor safety simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No thermal modeling, CFD, or calorimetry data available; hazard analysis is literature-based reasoning.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

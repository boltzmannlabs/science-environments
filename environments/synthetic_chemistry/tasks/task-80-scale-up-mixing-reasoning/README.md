# Task 80 — Scale-up mixing/heat-transfer regime reasoning

Folder identifier: `task-80-scale-up-mixing-reasoning`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Fast exothermic steps behave differently at kg vs lab scale (mixing time, heat-removal area/volume); scale-up failures trace to unreasoned regime changes.

## Main hypothesis

A regime comparison (mixing time class, surface/volume scaling, dosing control) for a designated lab-to-pilot scale-up predicts the supplied scale-up issue.

## Task objective

1. Compute regime scalars (area/volume ratio change, mixing-time class) from supplied vessel data
2. Identify the limiting regime for the exothermic step
3. Propose dosing/control mitigations
4. Compare against the supplied scale-up outcome (evaluator-only)

## Input specification

- Vessel data lab + pilot (supplied)
- Step thermochemistry class (supplied/cited)
- Regime template
- Supplied outcome (evaluator-only)

## Expected outcomes

- Regime scalar table
- Limiting-regime analysis
- Mitigations + verdict

## Measurable evaluation criteria

1. Scalars computed from supplied data
2. Limiting regime named with numbers
3. Mitigations tie to the limiting regime
4. Verdict honest

## Tool mapping

Agent-side calculations (AVAILABLE), literature retrieval (AVAILABLE); CFD UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Scalar reasoning, not CFD.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

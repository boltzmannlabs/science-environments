# Task 53 — Dissolution-profile reasoning for a BCS-class formulation candidate

Folder identifier: `task-53-dissolution-profile-reasoning`. Domain: **Analytical chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Dissolution failures (sink conditions, deaeration, apparenut supersaturation) are misdiagnosed without structured reasoning.

## Main hypothesis

A structured profile-reasoning pass (solubility, dose/solubility number, media, hydrodynamics) for a designated candidate anticipates the supplied profile's failure mode.

## Task objective

1. Compute dose/solubility-style numbers for a designated candidate
2. Reason media/hydrodynamic sensitivity
3. Predict the profile class (fast/sink-limited/supersaturated)
4. Compare against the supplied profile (evaluator-only)

## Input specification

- Candidate SMILES + dose (supplied)
- Solubility data (supplied/cited)
- Profile-class rubric
- Supplied profile (evaluator-only)

## Expected outcomes

- Numeric triage table
- Profile prediction + reasoning
- Verdict

## Measurable evaluation criteria

1. Numbers computed from supplied/cited solubility
2. Prediction total across profile classes
3. Reasoning names the governing lever
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), agent-side calculations (AVAILABLE); dissolution simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No biorelevant media modeling beyond supplied data.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

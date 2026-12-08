# Task 57 — Catalyst-poisoning reasoning for a feedstock impurity

Folder identifier: `task-57-heterogeneous-poisoning-reasoning`. Domain: **Catalysis**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Feed impurities (S, halides, bases) poison heterogeneous catalysts via distinct mechanisms; deactivation triage is experience-driven.

## Main hypothesis

Mechanism-class reasoning (strong chemisorption, oxidation-state change, pore blocking) for a designated catalyst/impurity pair matches the supplied deactivation observations.

## Task objective

1. Identify candidate poisoning mechanisms for the pair
2. Rank mechanisms by plausibility
3. Propose mitigation (guard bed, pretreatment, feed spec)
4. Compare against supplied deactivation observations (evaluator-only)

## Input specification

- Catalyst description + impurity (supplied)
- Mechanism reference table
- Supplied observations (evaluator-only)

## Expected outcomes

- Mechanism ranking
- Mitigation memo
- Verdict

## Measurable evaluation criteria

1. ≥3 mechanisms reasoned with distinct evidence
2. Mitigation ties to the top mechanism
3. No fabricated activity numbers
4. Verdict honest

## Tool mapping

Literature retrieval (AVAILABLE); poisoning model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning task; no kinetic deactivation model.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

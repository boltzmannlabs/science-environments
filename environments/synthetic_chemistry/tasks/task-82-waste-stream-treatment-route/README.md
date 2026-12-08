# Task 82 — Waste-stream treatment route reasoning

Folder identifier: `task-82-waste-stream-treatment-route`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Waste streams (salt-laden, halide-rich, solvent-mixed) need treatment routes balanced across regulation, cost, and recoverability; reasoning is ad hoc.

## Main hypothesis

A composition-first treatment analysis for a supplied waste stream ranks treatment routes matching the supplied plant practice.

## Task objective

1. Characterize the waste stream (composition, hazard classes, recoverable values)
2. Enumerate treatment routes (neutralization, incineration, recovery, biotreatment)
3. Score routes on regulation/cost/recoverability
4. Recommend and compare against supplied practice (evaluator-only)

## Input specification

- Waste-stream composition (supplied)
- Route reference table
- Scoring template
- Supplied practice (evaluator-only)

## Expected outcomes

- Stream characterization
- Route scoring
- Recommendation + verdict

## Measurable evaluation criteria

1. Characterization covers all hazard classes
2. ≥3 routes scored on all 3 axes
3. Recommendation names trade-offs
4. Verdict honest

## Tool mapping

Literature retrieval (AVAILABLE), agent-side scoring (AVAILABLE); effluent modeling UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; no regulatory filing.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

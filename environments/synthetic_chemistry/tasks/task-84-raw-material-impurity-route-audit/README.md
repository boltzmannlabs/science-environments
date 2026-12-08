# Task 84 — Raw-material impurity carryover audit

Folder identifier: `task-84-raw-material-impurity-route-audit`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Impurity carryover from raw materials depends on purge factors per step; audits need step-wise reasoning.

## Main hypothesis

A step-wise purge analysis (structural class: volatile, extractable, non-purgeable) for a designated route predicts which supplied raw-material impurities reach the API, matching the supplied spiking study.

## Task objective

1. Classify each supplied raw-material impurity by purge behavior
2. Trace each impurity step-wise with reasoning
3. Flag API-reaching impurities
4. Compare against the supplied spiking study (evaluator-only)

## Input specification

- Route + raw-material impurity list (supplied)
- Purge-class reference
- Spiking study (evaluator-only)

## Expected outcomes

- Purge classification table
- Step-wise trace
- Verdict

## Measurable evaluation criteria

1. Every impurity classified with cited basis
2. Trace covers every step
3. Flags traceable to classification
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), reasoning templates (AVAILABLE); spiking-simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade purge factors.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

# Task 99 — Cross-coupling library scale-up planning (media-chemistry to portfolio)

Folder identifier: `task-99-cross-coupling-library-scaling`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Scaling a med-chem cross-coupling to a library surfaces FG-tolerance failures (free NH/OH, heterocycle basics) that single-substrate runs hide.

## Main hypothesis

An FG-tolerance triage of a supplied substrate set against one coupling condition predicts which substrates fail, consistent with supplied single-run results.

## Task objective

1. Triage each supplied substrate for FG compatibility with the condition
2. Predict conversion class per substrate with reasoning
3. Flag condition variants needed for failures
4. Compare against supplied run results (evaluator-only)

## Input specification

- Substrate set SMILES (supplied)
- Coupling condition (supplied)
- FG-tolerance rules
- Supplied run results (evaluator-only)

## Expected outcomes

- Triage table
- Conversion-class predictions
- Variant flags + verdict

## Measurable evaluation criteria

1. Every substrate triaged
2. Predictions cite FG rules
3. Variants specific per failure
4. Verdict honest; no yields fabricated

## Tool mapping

RDKit (AVAILABLE), condition_recommendation (AVAILABLE, contrast), rule templates (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Conversion classes are reasoned, not measured.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

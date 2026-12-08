# Task 95 — 3D-printed dosage-form feasibility reasoning

Folder identifier: `task-95-3d-print-dosage-feasibility`. Domain: **Formulation**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

FDM/binder-jetting/semi-solid extrusion feasibility depends on API loading, thermal behavior, and dose uniformity; feasibility calls are informal.

## Main hypothesis

A feasibility analysis (thermal class vs process, loading ceiling, dose-uniformity class) for a candidate pair predicts feasibility consistent with literature precedents.

## Task objective

1. Characterize API thermal/loading constraints
2. Match process classes (FDM, binder jetting, SSE) to constraints
3. Reason dose-uniformity implications
4. Report feasibility verdict + precedent comparison (evaluator-only)

## Input specification

- Candidate properties (supplied)
- Process set (supplied)
- Feasibility template
- Precedents (evaluator-only)

## Expected outcomes

- Constraint profile
- Process matching
- Verdict

## Measurable evaluation criteria

1. Thermal constraints cited
2. Matching names process-specific limits
3. Verdict honest; no print runs claimed
4. Precedent comparison complete

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); printing UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; no printing enactment.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

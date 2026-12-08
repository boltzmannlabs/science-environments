# Task 46 — HPLC method-transfer audit with resolution-risk analysis

Folder identifier: `task-46-hplc-method-transfer-audit`. Domain: **Analytical chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

HPLC gradient transfers across column chemistries fail on critical-pair resolution; audits are usually post-hoc.

## Main hypothesis

A pre-transfer audit (retention-factor shifts, critical-pair resolution estimate, dwell-volume effects) predicts which transferred runs fail resolution, matching the supplied QC outcome.

## Task objective

1. Parse the source method (gradient, column, flow, temperature)
2. Model retention shift for the target column (documented proxies)
3. Estimate critical-pair resolution with stated assumptions
4. Flag at-risk peaks and propose method adjustments

## Input specification

- Source method + chromatogram description (supplied)
- Target column specs (supplied)
- Resolution-estimation protocol
- QC outcome (evaluator-only)

## Expected outcomes

- Transfer audit table
- At-risk peak flags
- Adjustment proposals

## Measurable evaluation criteria

1. Every peak in the supplied description addressed
2. Resolution estimates state assumptions explicitly
3. Flags tie to estimated values
4. No fabricated chromatograms

## Tool mapping

Literature/protocol reasoning (AVAILABLE), agent-side calculations (AVAILABLE); chromatography simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Retention proxies only; no real simulation.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

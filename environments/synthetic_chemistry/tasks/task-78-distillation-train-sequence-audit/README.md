# Task 78 — Solvent-recovery distillation sequence audit

Folder identifier: `task-78-distillation-train-sequence-audit`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Solvent-recovery trains face azeotropes and thermal limits; sequence audits before capital spend are rare.

## Main hypothesis

An azeotrope/thermal-stability analysis for a supplied mixed-solvent waste stream ranks separation sequences matching the literature/plant-verified preference.

## Task objective

1. Inventory the waste stream (solvents, azeotropes, thermal limits)
2. Enumerate candidate separation sequences
3. Score sequences (energy, azeotrope barriers, product purity)
4. Recommend a sequence and compare against the verified preference (evaluator-only)

## Input specification

- Waste-stream composition (supplied)
- Azeotrope/property tables (cited)
- Sequence-scoring template
- Verified preference (evaluator-only)

## Expected outcomes

- Stream inventory
- Sequence scoring table
- Recommendation + verdict

## Measurable evaluation criteria

1. All azeotropes identified from cited tables
2. ≥3 sequences scored consistently
3. Recommendation names the governing barrier
4. Verdict honest

## Tool mapping

Literature retrieval (AVAILABLE), agent-side scoring (AVAILABLE); distillation simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No rigorous column simulation.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

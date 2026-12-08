# Task 77 — Crystallization polymorph-risk reasoning for an API salt/free-base switch

Folder identifier: `task-77-crystallization-polymorph-risk`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Salt-to-free-base (or vice versa) switch crystallizations carry solvate/polymorph risk that is under-assessed pre-campaign.

## Main hypothesis

A risk analysis (solubility curves, supersaturation management, solvent–API H-bond inventory, temperature window) for a designated switch predicts the polymorph/solvate risk profile matching supplied crystallization outcomes.

## Task objective

1. Inventory API H-bond donors/acceptors and solvent interactions
2. Reason supersaturation management per candidate solvent
3. Flag solvate/polymorph risks with evidence
4. Compare against supplied outcomes (evaluator-only)

## Input specification

- API + solvent set (supplied)
- H-bond inventory protocol
- Risk template
- Supplied outcomes (evaluator-only)

## Expected outcomes

- Interaction inventory
- Risk flags
- Verdict

## Measurable evaluation criteria

1. Inventory complete (SMARTS + cited solvent data)
2. Every candidate solvent risk-flagged with reasons
3. Flags traceable to inventory
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); crystallization modeling UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; no solubility measurement.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

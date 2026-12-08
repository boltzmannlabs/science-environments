# Task 75 — Quantum-dot surface-ligand reasoning for a device application

Folder identifier: `task-75-quantum-dot-ligand-reasoning`. Domain: **Materials chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

QD ligand choice (L/X-type, chain length, hopping vs insulating) decides charge transport and stability; reasoning is empirical.

## Main hypothesis

A device-demand analysis (transport vs insulating, stability, processing) for a designated QD application ranks supplied ligands consistent with literature-reported device behavior.

## Task objective

1. Characterize the device demand (FET vs LED vs solar)
2. Classify supplied ligands (binding type, chain class, function)
3. Match ligands to demand with reasoning
4. Rank and compare against literature behavior (evaluator-only)

## Input specification

- Device description (supplied)
- Ligand set (supplied)
- Demand template
- Literature behavior (evaluator-only)

## Expected outcomes

- Demand analysis
- Ligand matching table
- Ranking + verdict

## Measurable evaluation criteria

1. Demand characterized specifically
2. Every ligand classified with cited type
3. Matching names the demand addressed
4. Verdict honest; no efficiency claims

## Tool mapping

Literature retrieval (AVAILABLE); QD simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

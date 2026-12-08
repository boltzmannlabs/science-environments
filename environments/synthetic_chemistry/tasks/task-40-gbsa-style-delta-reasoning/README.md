# Task 40 — Relative binding-free-energy ordering with explicit proxy labeling

Folder identifier: `task-40-gbsa-style-delta-reasoning`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Relative binding rankings drive triage, but free-energy methods are expensive; structured proxy reasoning is rarely documented.

## Main hypothesis

A structured proxy ranking (steric burial, H-bond count, lipophilic efficiency terms) correlates with the supplied experimental ΔΔG ordering better than raw affinity ordering.

## Task objective

1. Extract per-analogue structural deltas vs a common core
2. Build a proxy ΔΔG score with documented weights
3. Rank analogues and report confidence tiers
4. Compare against supplied experimental ordering (evaluator-only)

## Input specification

- Analogue series SMILES + measured ΔΔG (supplied; measured data evaluator-only)
- Proxy scoring template
- Confidence-tier rules

## Expected outcomes

- Delta table
- Proxy scores + tiers
- Ranking + correlation verdict

## Measurable evaluation criteria

1. Deltas computed per analogue (RDKit)
2. Weights documented and applied consistently
3. Tiers assigned per rules
4. Correlation verdict honest (Spearman or stated alternative)

## Tool mapping

RDKit (AVAILABLE), agent-side scoring code (AVAILABLE); FEP/docking UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Proxies are not free energies; no error bars from physics.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

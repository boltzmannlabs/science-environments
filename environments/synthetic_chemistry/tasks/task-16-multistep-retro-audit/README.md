# Task 16 — Multi-step retrosynthetic route audit with tool consensus

Folder identifier: `task-16-multistep-retro-audit`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Retrosynthesis engines disagree on plausible routes to complex intermediates, and practitioners lack a protocol for reconciling disagreement.

## Main hypothesis

Independent retro runs (different seed/config) share a core disconnection; consensus routes score higher on plausibility than any single engine's top-1.

## Task objective

1. Run retrosynthesis on a designated complex intermediate at three configurations/seeds
2. Cluster routes by disconnection pattern
3. Score consensus vs single-engine routes on step count, commercial availability of precursors, and functional-group compatibility
4. Write a ranked route set with disagreement analysis

## Input specification

- Complex intermediate SMILES (supplied)
- Three retrosynthesis configurations
- Clustering rubric
- Commercial-catalog availability rule

## Expected outcomes

- Clustered route sets with consensus core
- Ranked routes with step counts
- Disagreement analysis memo

## Measurable evaluation criteria

1. ≥1 retro run per config returns ≥10 routes
2. Consensus core identified or explicitly reported absent
3. Every route decomposed into purchasable-or-labeled precursors
4. Disagreement analysis present

## Tool mapping

retrosynthesis (AVAILABLE, multiple runs), RDKit validation (AVAILABLE); route-scoring heuristics are agent-authored (no dedicated scorer: PARTIAL).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No route-scoring oracle exists; plausibility is judged by rubric, not ground truth. Yields not predicted.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

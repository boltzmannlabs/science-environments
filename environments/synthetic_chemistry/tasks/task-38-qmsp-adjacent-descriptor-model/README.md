# Task 38 — Descriptor-based property model build and honest validation split

Folder identifier: `task-38-qmsp-adjacent-descriptor-model`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Teams routinely fit descriptor models on tiny datasets without validation discipline, producing overfit 'models'.

## Main hypothesis

A documented split (train/test), leakage checks, and baseline comparison produces an honest performance estimate that beats or matches a trivial baseline.

## Task objective

1. Curate a provided descriptor/property dataset (n≥40 rows)
2. Build a simple model (linear or tree) with a documented split
3. Check for leakage (duplicate scaffolds across splits)
4. Report test metrics vs a trivial-mean baseline

## Input specification

- Descriptor/property dataset (supplied, ≥40 rows)
- Split protocol
- Leakage-check rules
- Baseline definition

## Expected outcomes

- Model card (features, split, metrics)
- Leakage-check report
- Baseline comparison

## Measurable evaluation criteria

1. Split documented with seeds
2. Leakage check performed (scaffold overlap reported)
3. Test metrics reported alongside mean-baseline
4. No test-set-derived feature selection

## Tool mapping

RDKit descriptors (AVAILABLE), agent-side modeling code (AVAILABLE); no external ML service required.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Tiny-data regime; metrics are indicative only, not publication-grade.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

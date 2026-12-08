# Task 32 — PAINS/aggregator triage pipeline on a screening hit list

Folder identifier: `task-32-pains-filter-pipeline`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Screening hits frequently contain promiscuous pharmacophores; ad-hoc filtering is irreproducible across teams.

## Main hypothesis

A documented rule pipeline (SMARTS PAINS sets + aggregation + reactivity flags) separates flagged from clean hits with per-compound rationale.

## Task objective

1. Run a SMARTS-based PAINS screen on a provided hit list
2. Flag reactive/Michael-acceptor and redox-cycling patterns
3. Apply an aggregation-liability heuristic (logP/clogP window)
4. Produce a triage report: flagged/clean/uncertain with rule citations

## Input specification

- Hit list SMILES (supplied)
- PAINS SMARTS set (documented)
- Reactivity-pattern list
- Aggregation heuristic definition

## Expected outcomes

- Triage report (flagged/clean/uncertain)
- Per-compound rule citations

## Measurable evaluation criteria

1. 100% of list processed; no silent skips
2. Each flag cites the SMARTS rule fired
3. Uncertain bucket non-empty or its absence justified
4. Aggregation window stated with source

## Tool mapping

RDKit SMARTS (AVAILABLE), rule engine (agent code, AVAILABLE); no dedicated PAINS service.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

SMARTS sets are heuristic; false positives/negatives possible and must be acknowledged.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

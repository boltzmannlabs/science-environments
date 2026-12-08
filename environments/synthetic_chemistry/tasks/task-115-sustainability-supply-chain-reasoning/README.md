# Task 115 — Sustainability supply-chain reasoning for a critical reagent

Folder identifier: `task-115-sustainability-supply-chain-reasoning`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Critical reagents carry sustainability and supply risks (source geography, byproduct burden, substitutability) that route documents ignore.

## Main hypothesis

A risk-profile analysis (supply concentration class, byproduct burden, substitution feasibility) for a designated reagent ranks risks consistent with the supplied market/audit summary.

## Task objective

1. Profile the reagent's supply and sustainability aspects (cited)
2. Score risk classes per aspect
3. Reason substitution feasibility and lead-time class
4. Report risk profile and compare against the supplied summary (evaluator-only)

## Input specification

- Reagent description (supplied)
- Supply/market summary (supplied)
- Risk template
- Supplied summary (evaluator-only)

## Expected outcomes

- Risk profile
- Substitution analysis
- Verdict

## Measurable evaluation criteria

1. Aspects scored with cited basis
2. Substitution reasoning names blockers
3. Profile total
4. Verdict honest

## Tool mapping

Literature retrieval (AVAILABLE), reasoning templates (AVAILABLE); market-data service UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Public-source reasoning only.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

# Task 103 — Drug–drug interaction mechanism reasoning from clearance pathways

Folder identifier: `task-103-ddi-mechanism-reasoning`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

DDI risk follows from clearance-pathway overlap (CYP inhibition/induction, transporters); informal reasoning misses secondary pathways.

## Main hypothesis

A pathway-overlap analysis (designated victim drug vs perpetrator set, cited enzyme/transporter profiles) ranks DDI risk consistent with the supplied label/clinical observations.

## Task objective

1. Profile the victim drug's clearance pathways (cited)
2. Profile each perpetrator's inhibition/induction classes
3. Compute pathway overlap and rank risk
4. Compare against supplied observations (evaluator-only)

## Input specification

- Victim + perpetrator set (supplied)
- Enzyme/transporter reference (cited)
- Supplied observations (evaluator-only)

## Expected outcomes

- Pathway profiles
- Overlap ranking
- Verdict

## Measurable evaluation criteria

1. Pathway profiles cited, not recalled
2. Overlap reasoning names enzymes/transporters
3. Ranking total
4. Verdict honest; not medical advice

## Tool mapping

Literature retrieval (AVAILABLE), reasoning templates (AVAILABLE); DDI simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; label/clinical data supplied by harness.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

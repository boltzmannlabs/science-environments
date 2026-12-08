# Task 113 — CMC chemistry-section completeness reasoning

Folder identifier: `task-113-cmc-chemistry-section-reasoning`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

CMC (chemistry, manufacturing, controls) sections fail review on missing rationale links (attribute→method→control); structured completeness checks help.

## Main hypothesis

A linkage-completeness audit (every attribute has a method and a control; every control has a rationale) for a supplied chemistry section finds the same gaps as the supplied review comments.

## Task objective

1. Parse the supplied chemistry section
2. Build attribute→method→control linkage graph
3. Flag missing links with evidence
4. Compare against supplied review comments (evaluator-only)

## Input specification

- Chemistry section (supplied)
- Linkage template
- Review comments (evaluator-only)

## Expected outcomes

- Linkage graph
- Gap list
- Verdict

## Measurable evaluation criteria

1. Every attribute traced through links
2. Gaps cite the missing edge
3. No invented requirements
4. Verdict honest

## Tool mapping

Reasoning templates (AVAILABLE), graph checks (agent code, AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Document analysis; not regulatory submission.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

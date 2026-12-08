# Task 83 — Patent-claim route freedom-to-operate reasoning

Folder identifier: `task-83-patent-claim-route-audit`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Freedom-to-operate reasoning for synthesis routes requires mapping claims to chemical features; teams do it informally.

## Main hypothesis

A feature-mapping audit (claim elements vs route intermediates/conditions) for a supplied route and claim set flags the same claim-reading risks as supplied counsel analysis.

## Task objective

1. Parse supplied claim elements into chemical-feature terms
2. Map each route step to claim elements
3. Flag potential reading risks with element citations
4. Compare against supplied counsel analysis (evaluator-only)

## Input specification

- Route steps (supplied)
- Claim set (supplied)
- Feature-mapping template
- Counsel analysis (evaluator-only)

## Expected outcomes

- Element map
- Risk flags
- Verdict

## Measurable evaluation criteria

1. Every claim element mapped or explicitly unmapped
2. Flags cite elements + route steps
3. Reasoning labeled non-legal-advice
4. Verdict honest

## Tool mapping

RDKit feature matching (AVAILABLE), reasoning templates (AVAILABLE); legal analysis UNAVAILABLE (not provided).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Not legal advice; structural mapping only.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

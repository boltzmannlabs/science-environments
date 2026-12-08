# Task 87 — Excipient–API compatibility audit for a candidate tablet formulation

Folder identifier: `task-87-excipient-compatibility-audit`. Domain: **Formulation**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Excipient incompatibilities (Maillard amines, peroxide excipients, moisture-sensitive pairs) are catalogued but inconsistently checked at formulation design time.

## Main hypothesis

A pair-compatibility audit (functional-group rules + literature incompatibility table) for a candidate formulation flags the same known incompatibilities as the supplied compatibility dataset.

## Task objective

1. Inventory API and excipient functional groups
2. Apply compatibility rules (amine+aldehyde/sugar, peroxide+oxidizable, moisture)
3. Rank flags by severity with mitigations
4. Compare against the supplied dataset (evaluator-only)

## Input specification

- API + excipient list (supplied)
- Compatibility rule set
- Supplied dataset (evaluator-only)

## Expected outcomes

- Inventory
- Flag ranking + mitigations
- Verdict

## Measurable evaluation criteria

1. Every pair enumerated
2. Flags cite fired rules
3. Mitigations specific per flag
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), rule engine (agent code, AVAILABLE); stability study UNAVAILABLE (not enactable).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Literature-based rules only.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

# Task 81 — Reagent substitution scan for supply/ESG constraints

Folder identifier: `task-81-reagent-substitution-scan`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Reagent substitutions (cr(VI), Pd ligands,xBF solvents) are driven by supply/ESG but validated poorly; structured scans help.

## Main hypothesis

A constraint-first substitution scan for a designated transformation ranks substitutes that preserve conversion class while meeting the constraint, consistent with literature precedents.

## Task objective

1. Enumerate substitution candidates for the flagged reagent
2. Screen against constraints (supply, toxicity class, cost class, cited)
3. Reason conversion/selectivity preservation per substitute
4. Rank and compare against literature precedents (evaluator-only)

## Input specification

- Transformation + flagged reagent (supplied)
- Constraint list (supplied)
- Substitution reference
- Literature precedents (evaluator-only)

## Expected outcomes

- Substitute table
- Constraint screening
- Ranking + verdict

## Measurable evaluation criteria

1. Every substitute constraint-screened with cited values
2. Conversion reasoning specific per substitute
3. Ranking total
4. Verdict honest

## Tool mapping

Literature retrieval (AVAILABLE), RDKit (AVAILABLE); substitution model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Conversion-class reasoning, not measured yields.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

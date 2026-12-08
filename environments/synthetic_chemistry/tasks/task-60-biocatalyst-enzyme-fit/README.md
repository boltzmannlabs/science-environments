# Task 60 — Enzyme-catalyst fit analysis for a biocatalytic amination step

Folder identifier: `task-60-biocatalyst-enzyme-fit`. Domain: **Catalysis**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Biocatalytic route choices need enzyme-family fit plus engineering-feasibility reasoning; advisors rarely structure both.

## Main hypothesis

A family-fit analysis (substrate scope class, cofactor needs, stability windows) for a designated transformation identifies the literature enzyme family.

## Task objective

1. Characterize the transformation's substrate class and stereochemistry need
2. Rank enzyme families (transaminase, imine reductase, LAAO-type...)
3. Assess engineering needs (scope, stability, cofactor recycling)
4. Compare against the literature enzyme (evaluator-only)

## Input specification

- Transformation SMILES (supplied)
- Enzyme-family reference
- Engineering checklist
- Literature enzyme (evaluator-only)

## Expected outcomes

- Substrate characterization
- Family ranking
- Engineering memo + verdict

## Measurable evaluation criteria

1. Substrate class characterized structurally
2. ≥3 families reasoned with cofactor needs
3. Engineering memo specific (not generic)
4. Verdict honest

## Tool mapping

Literature retrieval (AVAILABLE), RDKit (AVAILABLE); enzyme-design tools UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Family-level advice only; no activity prediction.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

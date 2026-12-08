# Task 19 — Electrochemical transformation planning: paired vs undivided cell logic

Folder identifier: `task-19-electrochemical-route-audit`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Electrosynthesis requires cell-architecture choices (paired vs undivided, electrode material, supporting electrolyte) that generic condition tools do not represent.

## Main hypothesis

Forward prediction identifies the correct organic product of an electrochemical transformation, but cell-architecture reasoning must be supplied by the agent as an explicit design layer.

## Task objective

1. Run forward prediction on a designated electrochemical substrate pair
2. Identify oxidation/reduction site with RDKit-enforced reasoning
3. Design cell architecture (electrodes, electrolyte, divided/undivided)
4. Flag which tool outputs cannot represent electrochemistry

## Input specification

- Electrochemical substrate SMILES pair (supplied)
- Cell-design template
- Reference paper (evaluator-only)

## Expected outcomes

- Predicted product + site analysis
- Cell-architecture design memo
- Tool-gap flag list

## Measurable evaluation criteria

1. Top-1 product structurally valid
2. Redox-site reasoning names the oxidized/reduced atoms
3. Cell design includes electrode, electrolyte, configuration
4. Tool-gap list explicit

## Tool mapping

forward_reaction (AVAILABLE, no electrochemistry semantics), RDKit (AVAILABLE); electrochemical cell simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Tools cannot model electrode potentials, current efficiency, or divided-cell separation.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

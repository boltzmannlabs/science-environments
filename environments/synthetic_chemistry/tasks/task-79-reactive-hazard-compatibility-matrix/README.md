# Task 79 — Reactive-chemical compatibility audit for a process route

Folder identifier: `task-79-reactive-hazard-compatibility-matrix`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Route changes introduce reagent/solvent pairings with hidden incompatibilities (peroxides, acid/base, oxidizer/fuel); audits are reactive, not proactive.

## Main hypothesis

A pair-compatibility analysis for a supplied route (functional-group + known-incompatibility rules) flags the same hazardous pairings as a supplied incident/knowledge base.

## Task objective

1. Enumerate all reagent/solvent/material pairings per step
2. Apply incompatibility rules (oxidizer/fuel, acid/base, water-reactive, peroxide formers)
3. Rank flags by severity
4. Compare against the supplied knowledge base (evaluator-only)

## Input specification

- Route step list with materials (supplied)
- Incompatibility rule set
- Knowledge base (evaluator-only)

## Expected outcomes

- Pairing matrix
- Flag ranking
- Verdict

## Measurable evaluation criteria

1. All pairings enumerated (no silent skips)
2. Flags cite fired rules
3. Severity ranking justified
4. Verdict honest; no incident fabrication

## Tool mapping

Rule engine (agent code, AVAILABLE), literature retrieval (AVAILABLE); calorimetry UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Rules are literature-based; no DSC data.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

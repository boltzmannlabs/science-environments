# Task 67 — MOF linker + node selection reasoning for gas separation

Folder identifier: `task-67-mof-linker-selection`. Domain: **Materials chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

MOF selection for separations couples pore chemistry, aperture size, and stability; literature-driven selection is rarely structured for agents.

## Main hypothesis

A duty-first analysis (pore aperture target, functional-group polarity, stability class) over a supplied linker/node set selects the literature-validated MOF family.

## Task objective

1. Characterize the separation duty (sizes, polarizabilities, stability)
2. Profile a supplied linker/node set (aperture contributions, functional groups)
3. Reason shortlist per duty requirement
4. Compare against the literature-validated MOF (evaluator-only)

## Input specification

- Duty description (supplied)
- Linker/node set (supplied)
- Selection template
- Literature MOF (evaluator-only)

## Expected outcomes

- Duty characterization
- Shortlist reasoning
- Verdict

## Measurable evaluation criteria

1. Duty quantified with cited radii/properties
2. Shortlist cites duty requirements per candidate
3. Stability class addressed
4. Verdict honest

## Tool mapping

Literature retrieval (AVAILABLE), RDKit (AVAILABLE); pore-simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No GCMC/adsorption simulation; selection is reasoning-grade.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

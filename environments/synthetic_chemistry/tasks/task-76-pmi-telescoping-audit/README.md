# Task 76 — Process mass-intensity (PMI) audit with telescoping opportunities

Folder identifier: `task-76-pmi-telescoping-audit`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Process PMI is dominated by wash/extraction volumes rarely surfaced in med-chem routes; audits need structure.

## Main hypothesis

A stepwise PMI attribution for a designated route (solvent/water/reagent masses from given masses) identifies the top-2 PMI drivers and at least one credible telescoping merge.

## Task objective

1. Compute per-step mass intensities from supplied masses/volumes
2. Attribute PMI to drivers (solvent, water, reagents)
3. Identify telescoping candidates (compatibility + stability)
4. Report projected PMI reduction with stated assumptions

## Input specification

- Route with step masses/volumes (supplied)
- PMI computation protocol
- Telescoping compatibility rules
- Reference benchmark (evaluator-only)

## Expected outcomes

- Per-step PMI table
- Driver attribution
- Telescoping proposal + projection

## Measurable evaluation criteria

1. All steps computed from supplied data (no invented volumes)
2. Drivers ranked with numbers
3. Telescoping proposal checks compatibility (functional groups)
4. Projection states assumptions

## Tool mapping

Agent-side calculations (AVAILABLE), RDKit compatibility checks (AVAILABLE); process simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Based on supplied masses only.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.

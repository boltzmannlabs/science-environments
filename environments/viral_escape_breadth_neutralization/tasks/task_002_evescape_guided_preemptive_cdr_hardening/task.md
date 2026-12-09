# Task: task_002_evescape_guided_preemptive_cdr_hardening

**EVEscape-Guided Preemptive Escape-Resilient CDR Redesign**

## Description

Redesign CDR contacts of a reference anti-viral antibody or VHH to shift binding energetics away from high-EVEscape antigen hotspots toward evolutionarily constrained (low-EVEscape) epitope residues.

## Target

**Target:** SARS-CoV-2 Spike RBD (Ancestral Wuhan-Hu-1 → Temporally Held-Out Omicron XBB.1.5 / JN.1)\
**Reference Antibodies:** Sotrovimab / S309 ([PDB 6WPS](https://www.rcsb.org/structure/6WPS)) & Bebtelovimab / LY-CoV1404 ([PDB 7MMO](https://www.rcsb.org/structure/7MMO))\
**Reference Dataset:** Pre-Omicron EVEscape residue scores (*Nature* 2023, evescape.org)\
**Antibody Format:** mAb Fab/Fv bound to SARS-CoV-2 RBD\
**Objective:** Redesign CDR contacts away from high-EVEscape hotspots toward evolutionarily constrained epitope residues

## Starting Inputs

- Load parent antibody–antigen complex and pre-computed EVEscape residue scores (frozen prior to variant emergence).

## Design Constraints

- Preserve framework sequence and canonical disulfide bonds; cap CDR edits to declared mutation budget.
- Validate retention against both ancestral antigen and held-out future variants.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Escape resilience | Contact-weighted EVEscape score reduction & held-out variant ddG retention | Compared to unchanged parent mAb. |
| Developability | TAP / humanness / stability guardrails | Prevent trading escape resistance for aggregation. |

Source references: Thadani et al., *EVEscape* (*Nature* 622:818, 2023).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_002_evescape_guided_preemptive_cdr_hardening/reference.md).

## Expected Output

**Format:** `viral_breadth_bundle`\
**Directory after execution:** `results/task_002_evescape_guided_preemptive_cdr_hardening/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_002_evescape_guided_preemptive_cdr_hardening/<run_id>/` and configuration under `config/tasks/task_002_evescape_guided_preemptive_cdr_hardening/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Freeze pre-variant EVEscape inputs to enforce temporal honesty.

## Repository traceability

- task_id: `task_002_evescape_guided_preemptive_cdr_hardening`
- Environment: `viral_escape_breadth_neutralization`
- [Benchmark reference](../../benchmark/definitions/task_002_evescape_guided_preemptive_cdr_hardening/reference.md)
- [Execution records](../../runs/task_002_evescape_guided_preemptive_cdr_hardening/)

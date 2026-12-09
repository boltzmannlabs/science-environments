# Task: task_004_influenza_ha_stem_broadly_neutralizing_design

**Influenza HA Stem Group 1 + Group 2 Broadly Neutralizing Design**

## Description

Evaluate and optimize antibody or VHH binders targeting the conserved Influenza Hemagglutinin (HA) stem epitope for simultaneous cross-group breadth across Group 1 (H1, H5) and Group 2 (H3, H7) subtypes.

## Target

**Domain Context:** Conserved Influenza HA stem cross-group breadth\
**Evaluated Property / Endpoint:** Multi-subtype interface energy & geometric compatibility across H1/H5/H3/H7 (including Group 2 N38 glycan clash avoidance)\
**Molecular Format:** mAb Fab or VHH + trimeric HA stem\
**Primary Reference / Dataset:** Published HA stem bnAb complexes (FI6v3, CR9114, MEDI8852, SD36/SD38 VHHs) + Bloom Lab HA DMS\
**Objective:** Achieve cross-group HA stem breadth while accommodating Group 2 glycosylation

## Starting Inputs

- Load Group 1 (H1/H5) and Group 2 (H3/H7) HA stem structures with N-linked glycans explicitly preserved.

## Design Constraints

- Do not strip the conserved Group 2 HA1-N38 glycan during docking or scoring.
- Evaluate every candidate across all four subtypes (H1, H5, H3, H7).

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Cross-group breadth | Worst-subtype interface score (min-max breadth) & per-subtype ipTM/ddG | Prevents optimizing Group 1 at Group 2's expense. |
| Glycan clash check | Zero steric clashes with HA1-N38 glycan | Verified on Group 2 complexes. |

Source references: Corti et al. (*Science* 2011) FI6; Dreyfus et al. (*Science* 2012) CR9114; Laursen et al. (*Science* 2018) VHH SD36/SD38.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_004_influenza_ha_stem_broadly_neutralizing_design/reference.md).

## Expected Output

**Format:** `viral_breadth_bundle`\
**Directory after execution:** `results/task_004_influenza_ha_stem_broadly_neutralizing_design/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_004_influenza_ha_stem_broadly_neutralizing_design/<run_id>/` and configuration under `config/tasks/task_004_influenza_ha_stem_broadly_neutralizing_design/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Report Group 1 and Group 2 binding metrics separately.

## Repository traceability

- task_id: `task_004_influenza_ha_stem_broadly_neutralizing_design`
- Environment: `viral_escape_breadth_neutralization`
- [Benchmark reference](../../benchmark/definitions/task_004_influenza_ha_stem_broadly_neutralizing_design/reference.md)
- [Execution records](../../runs/task_004_influenza_ha_stem_broadly_neutralizing_design/)

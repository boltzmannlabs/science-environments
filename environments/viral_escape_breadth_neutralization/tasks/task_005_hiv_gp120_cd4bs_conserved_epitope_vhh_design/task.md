# Task: task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design

**HIV-1 gp120 CD4-Binding-Site Conserved Epitope VHH Design**

## Description

Design and evaluate long-CDR3 VHH nanobodies (or VRC01-class mAb variants) targeting the recessed, glycan-shielded HIV-1 gp120 CD4-binding site across multi-clade Env panels.

## Target

**Target:** HIV-1 Envelope gp120 / SOSIP Trimer CD4-Binding Site (Clades A, B, C — with N276/N386 glycan shield)\
**Reference Binders:** J3 VHH ([PDB 7LPN](https://www.rcsb.org/structure/7LPN)) & VRC01 Fab ([PDB 3NGB](https://www.rcsb.org/structure/3NGB))\
**Reference Dataset:** CATNAP HIV-1 bnAb neutralization database\
**Antibody Format:** Long-CDR3 VHH or VRC01-class Fab + gp120/SOSIP trimer\
**Objective:** Design glycan-compatible CD4bs binders achieving multi-clade breadth

## Starting Inputs

- Load multi-clade gp120 / SOSIP trimer structures with N276/N386 glycan context and reference J3 VHH.

## Design Constraints

- Preserve native VHH framework and inter-loop disulfide constraints.
- Explicitly score steric compatibility against the N276 glycan.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Pocket engagement | CD4bs epitope contact recall & buried surface area | Matched against J3 / VRC01 reference. |
| Multi-clade breadth | Interface retention across Clade A, B and C Env panels | Per-clade breakdown required. |

Source references: McCoy et al. (*J Exp Med* 2012) J3 VHH; Yoon et al. (*NAR* 2015) CATNAP database.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design/reference.md).

## Expected Output

**Format:** `viral_breadth_bundle`\
**Directory after execution:** `results/task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design/<run_id>/` and configuration under `config/tasks/task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Do not conflate monomeric gp120 binding with native SOSIP trimer accessibility.

## Repository traceability

- task_id: `task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design`
- Environment: `viral_escape_breadth_neutralization`
- [Benchmark reference](../../benchmark/definitions/task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design/reference.md)
- [Execution records](../../runs/task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design/)

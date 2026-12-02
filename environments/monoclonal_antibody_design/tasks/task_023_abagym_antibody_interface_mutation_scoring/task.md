# Task: task_023_abagym_antibody_interface_mutation_scoring

**EGFR / Cetuximab: Antibody Interface Mutation-Effect Scoring**

## Description

Score the cetuximab antibody-interface mutations in the AbAgym `EGFR_2013_Cetuximab` experiment against human EGFR. Retain the prepared source complex and mutation numbering, freeze computational scores, and evaluate their ordering and disruptive-mutation classification against the source DMS endpoint. Return a ranked, source-linked assessment of the antibody variants.

## Target

**Target:** Human EGFR, source extracellular-domain construct\
**Reference Antibody:** Cetuximab\
**Source Experiment:** `EGFR_2013_Cetuximab`\
**Reference Complex:** Source-prepared `Cetuximab_1yy9`, based on [PDB 1YY9](https://www.rcsb.org/structure/1YY9)\
**Source Chain Assignment:** Antibody H/L and antigen A in the prepared AbAgym structure\
**Candidate Set:** 659 unique antibody-side interface mutations in the verified full-interface CSV\
**Interface Definition:** Source 6 Å heavy-atom distance criterion\
**Evaluation Label:** Source `DMS_score`, interpreted using the EGFR experiment definition\
**Objective:** Cetuximab-interface mutation-effect ranking and disruption classification

## Starting Inputs

- Use the pinned `AbAgym_data_full_interface.csv`, selecting exact `DMS_name = EGFR_2013_Cetuximab` and antibody chains H/L. Retain `mut_name`, site, WT/mutant residue and all source score columns.
- Select `Cetuximab_1yy9` from the provider’s structure archive. Preserve source-prepared numbering and map it to the complete parent VH/VL sequences.
- Verify 659 unique selected mutation names against the actual CSV. The separate metadata file lists 608 interface mutations; retain this discrepancy in provenance and use the selected, hashed CSV as the population definition.

## Design Constraints

- Score the released antibody mutations without changing the EGFR antigen or adding antigen-side mutations. Verify every substitution against the prepared parent.
- Use raw `DMS_score` for the declared evaluation. Determine its binding/disruption orientation from the original EGFR assay and source controls before analysis; retain MinMax and rank-normalized columns as separate labels.
- Freeze computational scores and ranks before joining evaluation outcomes. Apply the top-5%-disruptive threshold to this EGFR interface population with the source tie rule.
- Report model failures and common evaluated intersections. Keep any separately defined nonredundant subset distinct from the full-interface population used here.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Mutation ordering | Within-EGFR Spearman ρ | Use a documented score orientation and the frozen source mutation population. |
| Disruption classification | ROC-AUC for the source top-5%-disruptive class | Record class counts, threshold, tie handling and matched mutation counts. |
| Selection and coverage | Top-20 predicted binding-retaining variants and scoring status | Retain stable mutation identities, parent mapping and every scheduled evaluation outcome. |

Source references: [AbAgym, mAbs 2025](https://doi.org/10.1080/19420862.2025.2592421), [3BioCompBio/AbAgym @ `87af82ad68bb`](https://github.com/3BioCompBio/AbAgym/tree/87af82ad68bb90921e15fb8b79c7bcb1d05b23d3).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_023_abagym_antibody_interface_mutation_scoring/reference.md).

## Expected Output

**Format:** `antibody_assessment_bundle`\
**Directory after execution:** `results/task_023_abagym_antibody_interface_mutation_scoring/<run_id>/`

The following files describe the required deliverables for a future recorded run:

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope and supporting artifact links.
- `candidates.csv`: complete candidate or variant inventory with stable IDs and scoring status.
- `shortlist.csv`: selected candidates, their ranks and the declared selection rule.
- `sequences.fasta`: paired VH/VL sequence records linked to candidate IDs.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `structures/`: generated or evaluated models when structural methods are used.
- `raw/`: native tool outputs and numerical scoring evidence.

For a completed run, retain methods and prepared inputs under `runs/task_023_abagym_antibody_interface_mutation_scoring/<run_id>/` and Agent-Scientist settings under `config/tasks/task_023_abagym_antibody_interface_mutation_scoring/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

The matching benchmark folder currently contains the published `reference.md`. Add `comparison.md` and `figures/` only after a completed calculation supplies the results.

## Important Instructions

- Select prediction methods independently within source-access and computational constraints.
- Keep EGFR-specific scores separate from the paper’s mixed-target, mixed-partner per-DMS averages.
- DMS mutation effects retain their source assay meaning and are not direct Kd or ΔΔG measurements. This paired cetuximab task is separate from task 008’s scFv-design objective.

## Repository traceability

- task_id: `task_023_abagym_antibody_interface_mutation_scoring`
- Environment: `monoclonal_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_023_abagym_antibody_interface_mutation_scoring/reference.md)
- [Execution records](../../runs/task_023_abagym_antibody_interface_mutation_scoring/)

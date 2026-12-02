# Task: task_022_abbind_antibody_binding_ddg_prediction

**HER2 / Trastuzumab: Antibody Mutation ΔΔG Prediction**

## Description

Predict mutation-associated binding free-energy changes for the trastuzumab–human HER2 records in AB-Bind, using PDB 1N8Z as the parent complex. Score all source variants under matched preparation conditions and evaluate predictions against the source binding ΔΔG records. Return candidate rankings with explicit treatment of repeated mutation strings, model coverage and assay provenance.

## Target

**Target:** Human HER2 (ERBB2), source 1N8Z extracellular construct\
**Reference Antibody:** Trastuzumab / Herceptin Fab\
**Reference Complex:** [PDB 1N8Z](https://www.rcsb.org/structure/1N8Z) and the AB-Bind prepared `1N8Z.pdb`\
**Source Dataset:** `AB-Bind_experimental_data.csv`, exact `#PDB = 1N8Z` records\
**Source Partner Mapping:** `C_HL` in AB-Bind; target C, antibody H/L in the source preparation\
**Candidate Set:** 38 experimental records, including repeated mutation strings with distinct reported values\
**Antibody Format:** Paired Fab variable domains\
**Evaluation Label:** `ddG(kcal/mol)`; ΔΔG = ΔG_mutant − ΔG_parent\
**Objective:** Parent-relative binding ΔΔG prediction and mutation ranking

## Starting Inputs

- Load the pinned experimental CSV and retain every 1N8Z row with a stable source-row ID, mutation notation, assay method, pH, temperature and ΔΔG value.
- Use the source-prepared 1N8Z structure and its partner mapping. Verify insertion-coded positions against the actual parent sequence before converting numbering.
- When using archived predictions, join to experimental records through documented residue mapping and assay provenance. Prediction files have different coverage; a mutation string alone cannot resolve repeated measurements.

## Design Constraints

- Preserve complete paired parent sequences and every unedited residue. Keep single- and multiple-substitution records identifiable.
- Use negative ΔΔG for improved binding and positive ΔΔG for weakened binding. Preserve calibrated energy units and identify uncalibrated ranking scores separately.
- Freeze model predictions before joining evaluation labels. Treat repeated mutation strings using a declared replicate/provenance policy; do not average distinct source measurements silently.
- Use Pearson correlation as the primary endpoint. Calculate improved-versus-weakened ROC-AUC only on an evaluated population containing both classes.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Energy-change agreement | Pearson r on matched experimental records | Report source row count, scored count, deduplication policy and matched count. |
| Mutation ordering | Spearman ρ | Retain ΔΔG sign and the same evaluated row population. |
| Improvement classification | ROC-AUC where both measured classes are present | Use −predicted ΔΔG; report class counts and the effect-size filter. |
| Candidate prioritization | Parent-relative scores, ranks and coverage | Return source-linked candidates with raw prediction artifacts. |

Source references: [AB-Bind original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4815335/), [DOI](https://doi.org/10.1002/pro.2829), [sarahsirin/AB-Bind-Database @ `f5af13df8000`](https://github.com/sarahsirin/AB-Bind-Database/tree/f5af13df80000ad9e438a6ccf1147bd5f9d55dba).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_022_abbind_antibody_binding_ddg_prediction/reference.md).

## Expected Output

**Format:** `antibody_assessment_bundle`\
**Directory after execution:** `results/task_022_abbind_antibody_binding_ddg_prediction/<run_id>/`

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

For a completed run, retain methods and prepared inputs under `runs/task_022_abbind_antibody_binding_ddg_prediction/<run_id>/` and Agent-Scientist settings under `config/tasks/task_022_abbind_antibody_binding_ddg_prediction/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

The matching benchmark folder currently contains the published `reference.md`. Add `comparison.md` and `figures/` only after a completed calculation supplies the results.

## Important Instructions

- Select methods independently within available resources.
- The inspected HER2 high-effect subset has no measured improved-binding examples at strict |ΔΔG| > 1 kcal/mol. Record that ROC-AUC as undefined rather than copying the whole-dataset AUC.
- This task evaluates an existing mutation panel and is separate from task 001, which generates new trastuzumab variants.

## Repository traceability

- task_id: `task_022_abbind_antibody_binding_ddg_prediction`
- Environment: `monoclonal_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_022_abbind_antibody_binding_ddg_prediction/reference.md)
- [Execution records](../../runs/task_022_abbind_antibody_binding_ddg_prediction/)

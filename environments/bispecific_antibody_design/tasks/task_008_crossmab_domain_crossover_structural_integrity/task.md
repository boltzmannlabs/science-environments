# Task: task_008_crossmab_domain_crossover_structural_integrity

**CrossMab (CH1–CL / VH–VL Crossover) Assembly Fidelity and Structural Stability Audit**

## Description

Evaluate and compare Roche CrossMab domain-crossover formats (CrossMab-Fab, CrossMab-CH1-CL, CrossMab-VH-VL) against wild-type Fab for cognate versus Bence-Jones-like mispaired assembly energies, elbow-angle geometry, and thermal stability.

## Target

**Targets:** Human VEGF-A × Human Angiopoietin-2 (Ang-2)\
**Reference Construct & Structures:** Faricimab / Vanucizumab (Roche CrossMab-CH1-CL); parental Fabs [PDB 1BJ1](https://www.rcsb.org/structure/1BJ1) (anti-VEGF) & [PDB 4ZFG](https://www.rcsb.org/structure/4ZFG) (anti-Ang-2)\
**Format:** CrossMab-Fab, CrossMab-CH1-CL, and CrossMab-VH-VL domain-crossover arms\
**Objective:** Quantify domain-crossover cognate vs. Bence-Jones pairing selectivity, elbow strain, and thermal stability

## Starting Inputs

- Load parental Fab structures and construct exact domain-swapped sequences (CH1–CL swap, VH–VL swap, and full Fab swap) with junction linkers.

## Design Constraints

- Model both cognate crossed arm and non-cognate / Bence-Jones (CL–LC) mispaired assemblies.
- Preserve antigen-binding CDR conformations (<1.0 A C-alpha RMSD vs. WT Fab).

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Pairing specificity | Cognate vs. mispaired / Bence-Jones interface ddG (kcal/mol) & ipTM | Lower mispaired energy flags side-product risk. |
| Structural strain | Elbow-angle deviation (deg), CDR backbone RMSD (A), and junction pLDDT | Benchmarked against WT parental Fab. |
| Thermal stability | Predicted Fab folding ddG (kcal/mol) | Compares CH1–CL vs. VH–VL crossover stability. |

Source references: Schaefer et al., *PNAS* 108:11187 (2011); CrossMab integrative Cryo-EM/SAXS/MD studies (2020–2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_008_crossmab_domain_crossover_structural_integrity/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_008_crossmab_domain_crossover_structural_integrity/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_008_crossmab_domain_crossover_structural_integrity/<run_id>/` and configuration under `config/tasks/task_008_crossmab_domain_crossover_structural_integrity/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_008_crossmab_domain_crossover_structural_integrity`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_008_crossmab_domain_crossover_structural_integrity/reference.md)
- [Execution records](../../runs/task_008_crossmab_domain_crossover_structural_integrity/)

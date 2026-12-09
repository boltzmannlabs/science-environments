# Task: task_009_ortholog_and_cross_species_breadth_panel

**Species Cross-Reactivity Engineering (Human / Cyno / Mouse Orthologs)**

## Description

Engineer or rank antibody/VHH variants that retain high-affinity binding to human target and cynomolgus monkey (and/or murine) orthologs required for GLP toxicology studies, while rejecting closely related human paralogs.

## Target

**Target:** Human PD-1 (Positive), Cynomolgus Monkey PD-1 (Positive), Mouse PD-1 (Positive) vs. Human CD28 & CTLA-4 (Negative Paralogs)\
**Reference Antibodies:** Pembrolizumab ([PDB 5GGS](https://www.rcsb.org/structure/5GGS)) & Nivolumab ([PDB 5WT9](https://www.rcsb.org/structure/5WT9))\
**Antibody Format:** Paired VH/VL Fab/Fv + ortholog/paralog target panel\
**Objective:** Engineer human/cyno/mouse cross-reactivity for GLP toxicology while maintaining strict paralog rejection

## Starting Inputs

- Load human target complex, cyno/mouse ortholog sequences (highlighting epitope substitutions), and off-target human paralog structure.

## Design Constraints

- Evaluate positive (human, cyno, mouse) and negative (paralog) targets under identical scoring protocols.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Cross-reactivity | Human and cyno/mouse interface ddG retention (<1.0 kcal/mol gap) | Enables NHP/rodent toxicology. |
| Paralog selectivity | Off-target human paralog rejection margin | Prevents on-family off-target toxicity. |

Source references: `research/antibody_design/research-notes.md` (specificity/breadth axis); SAbDab ortholog panels.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_009_ortholog_and_cross_species_breadth_panel/reference.md).

## Expected Output

**Format:** `viral_breadth_bundle`\
**Directory after execution:** `results/task_009_ortholog_and_cross_species_breadth_panel/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_009_ortholog_and_cross_species_breadth_panel/<run_id>/` and configuration under `config/tasks/task_009_ortholog_and_cross_species_breadth_panel/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Report positive-panel breadth and negative-panel selectivity as two separate numbers.

## Repository traceability

- task_id: `task_009_ortholog_and_cross_species_breadth_panel`
- Environment: `viral_escape_breadth_neutralization`
- [Benchmark reference](../../benchmark/definitions/task_009_ortholog_and_cross_species_breadth_panel/reference.md)
- [Execution records](../../runs/task_009_ortholog_and_cross_species_breadth_panel/)

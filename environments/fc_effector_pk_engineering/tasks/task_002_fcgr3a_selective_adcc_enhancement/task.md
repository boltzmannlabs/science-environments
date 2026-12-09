# Task: task_002_fcgr3a_selective_adcc_enhancement

**FcγRIIIA-Selective ADCC Enhancement Over FcγRIIB and FcγRIIIB**

## Description

Design and rank IgG1 Fc variants that enhance activating FcγRIIIA binding (ADCC) while minimizing binding to inhibitory FcγRIIB and the >95%-sequence-identical neutrophil decoy receptor FcγRIIIB.

## Target

**Target:** Human FcγRIIIA (CD16a-158V/F) vs. Inhibitory FcγRIIB (CD32b) and Decoy FcγRIIIB (CD16b)\
**Reference Construct:** Human IgG1 Fc WT and S239D/I332E (DE)\
**Reference Complexes:** [PDB 3SGJ](https://www.rcsb.org/structure/3SGJ) (Fc–FcγRIIIA) & [PDB 3WJJ](https://www.rcsb.org/structure/3WJJ) (Fc–FcγRIIB)\
**Antibody Format:** Human IgG1 Fc dimer (N297 glycan context documented)\
**Objective:** Enhance activating FcγRIIIA binding while minimizing FcγRIIB and >95%-identical FcγRIIIB engagement

## Starting Inputs

- Load IgG1 Fc structures bound to FcγRIIIA (e.g., 3SGJ), FcγRIIB (3WJJ) and FcγRIIIB with EU numbering.

## Design Constraints

- Document N297 glycosylation state explicitly; do not silently omit core fucose/glycan when scoring.
- Include WT IgG1 and S239D/I332E (DE) as matched controls.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Activating gain | Predicted ddG_bind(FcγRIIIA-158V and 158F) | Both polymorphic allotypes reported. |
| Decoy/inhibitory selectivity | Selectivity ratio vs. FcγRIIB and FcγRIIIB | Matched scoring protocol across all 3 receptors. |

Source references: Lazar et al., *PNAS* 103:4005 (2006, PMID: 16537476); Irvine et al., *FcGPT* (bioRxiv 2025/2026).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_002_fcgr3a_selective_adcc_enhancement/reference.md).

## Expected Output

**Format:** `fc_engineering_bundle`\
**Directory after execution:** `results/task_002_fcgr3a_selective_adcc_enhancement/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_002_fcgr3a_selective_adcc_enhancement/<run_id>/` and configuration under `config/tasks/task_002_fcgr3a_selective_adcc_enhancement/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Highlight the >95% sequence identity challenge between FcγRIIIA and FcγRIIIB.

## Repository traceability

- task_id: `task_002_fcgr3a_selective_adcc_enhancement`
- Environment: `fc_effector_pk_engineering`
- [Benchmark reference](../../benchmark/definitions/task_002_fcgr3a_selective_adcc_enhancement/reference.md)
- [Execution records](../../runs/task_002_fcgr3a_selective_adcc_enhancement/)

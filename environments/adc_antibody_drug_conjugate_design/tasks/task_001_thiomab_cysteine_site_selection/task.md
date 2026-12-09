# Task: task_001_thiomab_cysteine_site_selection

**THIOMAB Site-Specific Engineered Cysteine Selection**

## Description

Screen candidate heavy- and light-chain constant/framework positions on an IgG1 Fab/Fc for engineered cysteine (THIOMAB) conjugation, balancing partial solvent exposure (protecting the maleimide-thiol bond from retro-Michael exchange), high conjugation accessibility, and minimal folding destabilization.

## Target

**Target:** Human HER2 (ERBB2) — Trastuzumab IgG1 THIOMAB Site-Specific Conjugation Scaffold\
**Reference Antibody & Sites:** Trastuzumab Fab ([PDB 1N8Z](https://www.rcsb.org/structure/1N8Z)) & IgG1 Fc ([PDB 1HZH](https://www.rcsb.org/structure/1HZH)); positive controls HC-A114C, LC-V205C, HC-S400C\
**Antibody Format:** Full-length IgG1 / Fab + Fc THIOMAB\
**Objective:** Rank engineered cysteine sites for high plasma maleimide stability, homogeneous DAR 2/4, and minimal folding ddG

## Starting Inputs

- Load IgG1 Fab and Fc crystal structures with EU/Kabat numbering and protected CDR/FcRn/interchain-disulfide masks.

## Design Constraints

- Exclude all CDR residues, buried core residues (rSASA < 10%), and residues within 8 A of native interchain disulfides.
- Include HC-A114C and LC-V205C as positive reference controls.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Site recovery | Rank of validated THIOMAB sites (HC-A114C, LC-V205C, HC-S400C) in top-15% | Benchmarked against published site stability. |
| Structural integrity | Cys-mutant folding ddG (<1.5 kcal/mol) & zero native disulfide clash | Verified with FoldX/Rosetta/ThermoMPNN. |

Source references: Junutula et al., *Nat Biotechnol* 26:925 (2008); Shen et al., *Nat Biotechnol* 30:184 (2012); *ADCdb* (*NAR* 2024).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_001_thiomab_cysteine_site_selection/reference.md).

## Expected Output

**Format:** `adc_design_bundle`\
**Directory after execution:** `results/task_001_thiomab_cysteine_site_selection/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_001_thiomab_cysteine_site_selection/<run_id>/` and configuration under `config/tasks/task_001_thiomab_cysteine_site_selection/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Explicitly distinguish over-exposed sites (prone to retro-Michael deconjugation in plasma) from partially shielded positively charged pockets (promoting succinimide ring hydrolysis and plasma stability).

## Repository traceability

- task_id: `task_001_thiomab_cysteine_site_selection`
- Environment: `adc_antibody_drug_conjugate_design`
- [Benchmark reference](../../benchmark/definitions/task_001_thiomab_cysteine_site_selection/reference.md)
- [Execution records](../../runs/task_001_thiomab_cysteine_site_selection/)

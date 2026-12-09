# Task: task_004_enzymatic_conjugation_tag_placement

**Enzymatic Conjugation Tag and Site Placement (Sortase A / mTGase / AJICAP)**

## Description

Design and evaluate placement of enzymatic conjugation motifs (microbial transglutaminase Q295/LLQG, Sortase A LPETG, or Fc-affinity AJICAP lysine-targeted sites) for homogeneous site-specific ADC assembly.

## Target

**Domain Context:** Chemoenzymatic site-specific ADC conjugation\
**Evaluated Property / Endpoint:** Motif solvent accessibility, conformational flexibility, FcRn/FcγR non-interference and immunogenicity risk\
**Molecular Format:** IgG1 Fc / Fab with engineered enzymatic recognition site\
**Primary Reference / Dataset:** Published mTGase (Q295 / aglycosylated N297Q) and Sortase A / AJICAP conjugation site panels\
**Objective:** Maximize site-specific enzymatic accessibility without disrupting FcRn recycling or introducing T-cell epitopes

## Starting Inputs

- Load IgG1 Fc/Fab structures with candidate C-terminal/loop insertion or Q295/K248/K288 conjugation sites.

## Design Constraints

- Verify zero steric occlusion of the FcRn binding site (His310/His435 region) and antigen-binding CDRs.
- Screen all inserted recognition tags (e.g., LLQG, LPETG) for MHC-II immunogenicity risk.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Accessibility & geometry | Tag/residue rSASA (>40%) and local backbone B-factor/pLDDT flexibility | Required for enzyme active-site engagement. |
| Safety & function | FcRn interface preservation + MHC-II epitope count | Compared against untagged parent. |

Source references: Dennler et al. (*Bioconjug Chem* 2014) mTGase Q295; Yamada et al. (*Angew Chem* 2019) AJICAP.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_004_enzymatic_conjugation_tag_placement/reference.md).

## Expected Output

**Format:** `adc_design_bundle`\
**Directory after execution:** `results/task_004_enzymatic_conjugation_tag_placement/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_004_enzymatic_conjugation_tag_placement/<run_id>/` and configuration under `config/tasks/task_004_enzymatic_conjugation_tag_placement/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Document whether N297 deglycosylation/mutation is required to expose Q295 for mTGase.

## Repository traceability

- task_id: `task_004_enzymatic_conjugation_tag_placement`
- Environment: `adc_antibody_drug_conjugate_design`
- [Benchmark reference](../../benchmark/definitions/task_004_enzymatic_conjugation_tag_placement/reference.md)
- [Execution records](../../runs/task_004_enzymatic_conjugation_tag_placement/)

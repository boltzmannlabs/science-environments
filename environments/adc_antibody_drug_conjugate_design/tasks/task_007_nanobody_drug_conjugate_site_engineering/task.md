# Task: task_007_nanobody_drug_conjugate_site_engineering

**Nanobody-Drug Conjugate (NDC) Site Selection and Paratope Protection**

## Description

Select site-specific conjugation positions (C-terminal Cys/sortase or distal framework Cys) on a ~15 kDa VHH nanobody for drug conjugation (NDC), avoiding paratope interference, FR2 aggregation patches, and excessive renal-charge disruption.

## Target

**Target:** Human HER2 Domain I & Human EGFR Domain III (Nanobody-Drug Conjugates)\
**Reference Nanobodies:** Anti-HER2 2Rs15d ([PDB 5MY6](https://www.rcsb.org/structure/5MY6)) & Anti-EGFR 7D12 ([PDB 4KRL](https://www.rcsb.org/structure/4KRL))\
**Antibody Format:** Single-domain VHH (~15 kDa) + site-specific linker-payload\
**Objective:** Select conjugation sites >=15 A from the paratope while protecting FR2 hallmarks and VHH stability

## Starting Inputs

- Load VHH–antigen complex structure with IMGT CDR boundaries and FR2 hydrophilic hallmark residues annotated.

## Design Constraints

- Protect all CDR1–3 loops, the canonical VHH intradomain disulfide (C23–C104), and FR2 hallmark residues (F/Y37, E44, R45, G/F47).
- Require >=15 A distance between conjugation attachment atom and nearest antigen heavy atom.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Paratope safety | Minimum conjugation-to-antigen distance (>=15 A) & interface ddG shift (<0.3 kcal/mol) | Verified in complex. |
| Developability | VHH folding ddG + delta hydrophobic surface area + net charge shift | Flag aggregation or renal-charge spikes. |

Source references: Fang et al. (*Angew Chem* 2016) sortase VHH conjugates; recent NDC solid-tumor engineering reviews (2023–2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_007_nanobody_drug_conjugate_site_engineering/reference.md).

## Expected Output

**Format:** `adc_design_bundle`\
**Directory after execution:** `results/task_007_nanobody_drug_conjugate_site_engineering/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_007_nanobody_drug_conjugate_site_engineering/<run_id>/` and configuration under `config/tasks/task_007_nanobody_drug_conjugate_site_engineering/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Note that unmodified VHH NDCs undergo rapid renal clearance unless paired with an albumin-binding half-life-extension domain.

## Repository traceability

- task_id: `task_007_nanobody_drug_conjugate_site_engineering`
- Environment: `adc_antibody_drug_conjugate_design`
- [Benchmark reference](../../benchmark/definitions/task_007_nanobody_drug_conjugate_site_engineering/reference.md)
- [Execution records](../../runs/task_007_nanobody_drug_conjugate_site_engineering/)

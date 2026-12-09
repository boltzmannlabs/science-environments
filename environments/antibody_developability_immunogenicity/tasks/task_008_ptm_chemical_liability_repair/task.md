# Task: task_008_ptm_chemical_liability_repair

**Structure-Aware PTM Chemical Liability Scanning and Repair**

## Description

Detect solvent-exposed chemical degradation motifs (Asn deamidation NG/NS/NT, Asp isomerization DG/DS, Met/Trp oxidation, N-linked glycosylation N-X-S/T, fragmentation DP) in mAb CDRs and design conservative liability-removing variants that preserve complex interface stability.

## Target

**Target:** Human HER2 (ERBB2) & Human VEGF-A — CDR Chemical Liability Sites\
**Reference Antibodies:** Trastuzumab (CDR-L1 Asn30 deamidation / CDR-H2 Asp102 isomerization, [PDB 1N8Z](https://www.rcsb.org/structure/1N8Z)) & Bevacizumab ([PDB 1BJ1](https://www.rcsb.org/structure/1BJ1))\
**Evaluated Property / Endpoint:** Solvent-exposed CDR PTM motif removal + interface ddG & CDR RMSD retention\
**Antibody Format:** Paired VH/VL Fab–antigen complexes\
**Objective:** Eliminate exposed Asn/Asp/Met/Trp/N-glycan CDR liabilities while preserving antigen binding

## Starting Inputs

- Load antibody–antigen complex PDBs with annotated CDR chemical liability sites.

## Design Constraints

- Prioritize solvent-exposed liabilities (relative SASA > 20%) and flexible loop positions.
- Restrict edits strictly to the liability motif and immediate flanking positions; preserve canonical CDR backbone.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Liability clearance | Fraction of exposed CDR PTM motifs removed | Verified by sequence + 3D SASA audit. |
| Binding & fold retention | Predicted interface ddG, complex ipTM/pAE, CDR C-alpha RMSD | Compared against unchanged wild-type parent. |

Source references: Sydow et al. (*PLOS ONE* 2014) Asn deamidation/Asp isomerization; Lu et al. (*mAbs* 2019) clinical mAb PTM survey.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_008_ptm_chemical_liability_repair/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_008_ptm_chemical_liability_repair/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_008_ptm_chemical_liability_repair/<run_id>/` and configuration under `config/tasks/task_008_ptm_chemical_liability_repair/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Do not mutate buried framework motifs that have negligible experimental degradation risk.

## Repository traceability

- task_id: `task_008_ptm_chemical_liability_repair`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_008_ptm_chemical_liability_repair/reference.md)
- [Execution records](../../runs/task_008_ptm_chemical_liability_repair/)

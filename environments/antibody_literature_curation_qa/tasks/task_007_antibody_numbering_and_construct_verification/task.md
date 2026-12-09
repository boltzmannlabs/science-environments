# Task: task_007_antibody_numbering_and_construct_verification

**Antibody Numbering Crosswalk (IMGT / Kabat / Chothia) and Construct Audit**

## Description

Verify variable-domain sequences, map residue indices accurately across IMGT, Kabat, Chothia and AHo numbering schemes, and catch construct errors (truncated FR1/FR4, retained signal peptides, swapped chains, missing disulfides).

## Target

**Domain Context:** Foundational antibody sequence-to-structure hygiene\
**Evaluated Property / Endpoint:** 100% residue-mapping accuracy and defect-detection F1\
**Molecular Format:** Numbering crosswalk JSON/CSV + defect audit\
**Primary Reference / Dataset:** IMGT / SAbDab / Thera-SAbDab verified sequences + synthetic/real defect panel\
**Objective:** Eliminate off-by-one CDR and mutation-position errors in downstream design pipelines

## Starting Inputs

- Load antibody/VHH sequences and PDB coordinate files with mixed author/IMGT/Kabat mutation annotations.

## Design Constraints

- Verify canonical conserved cysteines (IMGT C23, C104) and tryptophan (W41) in every variable domain.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Crosswalk accuracy | Exact residue-index mapping across IMGT/Kabat/Chothia | 100% required on valid domains. |
| Defect detection | Precision/recall on truncations, leader peptides, chain swaps and broken disulfides | Deterministic test suite. |

Source references: Lefranc et al., *IMGT* (*Dev Comp Immunol* 2003); Dunbar & Deane, *ANARCI* (*Bioinformatics* 2016).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_007_antibody_numbering_and_construct_verification/reference.md).

## Expected Output

**Format:** `antibody_curation_qa_bundle`\
**Directory after execution:** `results/task_007_antibody_numbering_and_construct_verification/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_007_antibody_numbering_and_construct_verification/<run_id>/` and configuration under `config/tasks/task_007_antibody_numbering_and_construct_verification/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Always preserve original author numbering alongside canonical IMGT numbering.

## Repository traceability

- task_id: `task_007_antibody_numbering_and_construct_verification`
- Environment: `antibody_literature_curation_qa`
- [Benchmark reference](../../benchmark/definitions/task_007_antibody_numbering_and_construct_verification/reference.md)
- [Execution records](../../runs/task_007_antibody_numbering_and_construct_verification/)

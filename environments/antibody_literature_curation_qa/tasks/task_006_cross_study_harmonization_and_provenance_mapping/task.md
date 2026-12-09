# Task: task_006_cross_study_harmonization_and_provenance_mapping

**Cross-Study Antibody Data Harmonization and Provenance Mapping**

## Description

Reconcile conflicting affinity, potency, or developability measurements reported for the same antibody clone across multiple papers, patents and databases (SAbDab, Thera-SAbDab, CoV-AbDab) by tracing construct, format and assay-condition differences.

## Target

**Domain Context:** Multi-source biomedical dataset deduplication and conflict resolution\
**Evaluated Property / Endpoint:** Accurate conflict-cause attribution and canonical sequence-hash deduplication\
**Molecular Format:** Harmonized provenance table CSV + conflict report\
**Primary Reference / Dataset:** Cross-linked SAbDab / Thera-SAbDab / ABDataBench multi-document clusters\
**Objective:** Prevent silent averaging of incompatible measurements across Fab vs. IgG or different antigen constructs

## Starting Inputs

- Load multi-document records referencing overlapping therapeutic or research clones.

## Design Constraints

- Canonicalize clones by exact variable-domain sequence hash, not by ambiguous clone names.
- Never average incompatible formats (e.g., Fab Kd vs. IgG avidity Kd) or different antigen isoforms.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Deduplication F1 | Exact sequence-hash entity clustering F1 | Catches aliases and renamed clones. |
| Conflict attribution | Accuracy explaining numeric discrepancies via format/assay metadata | Deterministic checklist. |

Source references: GAIR-NLP, *ABDataBench* (EMNLP 2026); Raybould et al., *Thera-SAbDab* (*NAR* 2020).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_006_cross_study_harmonization_and_provenance_mapping/reference.md).

## Expected Output

**Format:** `antibody_curation_qa_bundle`\
**Directory after execution:** `results/task_006_cross_study_harmonization_and_provenance_mapping/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_006_cross_study_harmonization_and_provenance_mapping/<run_id>/` and configuration under `config/tasks/task_006_cross_study_harmonization_and_provenance_mapping/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Preserve raw source records alongside harmonized views.

## Repository traceability

- task_id: `task_006_cross_study_harmonization_and_provenance_mapping`
- Environment: `antibody_literature_curation_qa`
- [Benchmark reference](../../benchmark/definitions/task_006_cross_study_harmonization_and_provenance_mapping/reference.md)
- [Execution records](../../runs/task_006_cross_study_harmonization_and_provenance_mapping/)

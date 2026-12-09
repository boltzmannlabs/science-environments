# Task: task_001_abdatabench_paper_22field_record_extraction

**ABDataBench 22-Field Evidence-Grounded Antibody Record Extraction**

## Description

Extract complete, evidence-grounded antibody records from heterogeneous scientific papers and supplementary tables into the ABDataBench 22-field schema (Core, Standard, Auxiliary fields) with exact source-span attribution.

## Target

**Domain Context:** Automated biomedical literature curation for AI-ready antibody datasets\
**Evaluated Property / Endpoint:** Entity F1, field-level exact/semantic accuracy, sequence accuracy, and hallucination/over-generation rate\
**Molecular Format:** Structured JSON records + provenance spans\
**Primary Reference / Dataset:** ABDataBench (`GAIR-NLP/ABDataBench`, EMNLP / ACL Anthology 2026)\
**Objective:** Assemble clean antibody-level records without sequence attribution errors or over-generation

## Starting Inputs

- Load pinned ABDataBench OCR/PDF document bundle and 22-field JSON schema (pin exact GitHub release hash).

## Design Constraints

- Every non-null extracted field must carry a verifiable source span (document, page/table, quote).
- Use explicit `null`/`unresolved` for missing fields; never infer unstated sequences or Kd values.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Entity & field accuracy | Antibody recall/precision/F1 and per-tier (Core/Standard/Auxiliary) accuracy | Graded against pinned ABDataBench gold records. |
| Attribution integrity | Sequence-to-clone attribution accuracy & over-generation rate | Catches known agent failure modes. |

Source references: GAIR-NLP, *ABDataBench & ABCurator* (*EMNLP / ACL Anthology*, Oct 2026; `github.com/GAIR-NLP/ABDataBench`).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_001_abdatabench_paper_22field_record_extraction/reference.md).

## Expected Output

**Format:** `antibody_curation_qa_bundle`\
**Directory after execution:** `results/task_001_abdatabench_paper_22field_record_extraction/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_001_abdatabench_paper_22field_record_extraction/<run_id>/` and configuration under `config/tasks/task_001_abdatabench_paper_22field_record_extraction/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Pin the exact dataset release and reconcile document/record counts (paper reports 44 docs/279 records; GitHub release may differ — record exact snapshot).

## Repository traceability

- task_id: `task_001_abdatabench_paper_22field_record_extraction`
- Environment: `antibody_literature_curation_qa`
- [Benchmark reference](../../benchmark/definitions/task_001_abdatabench_paper_22field_record_extraction/reference.md)
- [Execution records](../../runs/task_001_abdatabench_paper_22field_record_extraction/)

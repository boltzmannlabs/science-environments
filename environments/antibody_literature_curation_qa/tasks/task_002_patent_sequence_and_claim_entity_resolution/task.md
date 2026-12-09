# Task: task_002_patent_sequence_and_claim_entity_resolution

**Patent Sequence Listing (SEQ ID NO) and Clone-to-Claim Resolution**

## Description

Parse antibody patent specifications, claims, and ST.25/ST.26 sequence listings to accurately pair heavy/light/VHH chains (SEQ ID NOs) with clone names, target antigens, and disclosed binding/functional tables.

## Target

**Domain Context:** Patent intelligence and sequence-to-property curation\
**Evaluated Property / Endpoint:** Paired-chain SEQ ID NO resolution accuracy and claim-scope precision\
**Molecular Format:** Structured clone-to-SEQ-ID crosswalk CSV/JSON + FASTA\
**Primary Reference / Dataset:** ABDataBench patent subset + public USPTO/EPO antibody patents\
**Objective:** Eliminate heavy/light mispairing and claim-vs-example confusion in patent curation

## Starting Inputs

- Load pinned patent text, tables and sequence-listing files.

## Design Constraints

- Validate every extracted VH/VL/VHH sequence with ANARCI (flag signal peptides or constant regions still attached).
- Distinguish exemplified clones from broad Markush/consensus claim sequences.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Pairing accuracy | Exact VH+VL (or VHH) pairing F1 and sequence identity (100% exact match) | Zero single-residue OCR errors tolerated. |
| Claim distinction | Precision separating exemplified vs. claimed sequences | Graded against expert gold crosswalk. |

Source references: GAIR-NLP, *ABDataBench* (EMNLP 2026); WIPO ST.26 sequence listing standard.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_002_patent_sequence_and_claim_entity_resolution/reference.md).

## Expected Output

**Format:** `antibody_curation_qa_bundle`\
**Directory after execution:** `results/task_002_patent_sequence_and_claim_entity_resolution/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_002_patent_sequence_and_claim_entity_resolution/<run_id>/` and configuration under `config/tasks/task_002_patent_sequence_and_claim_entity_resolution/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Record exact SEQ ID NOs and strip/annotate leader peptides separately from mature variable domains.

## Repository traceability

- task_id: `task_002_patent_sequence_and_claim_entity_resolution`
- Environment: `antibody_literature_curation_qa`
- [Benchmark reference](../../benchmark/definitions/task_002_patent_sequence_and_claim_entity_resolution/reference.md)
- [Execution records](../../runs/task_002_patent_sequence_and_claim_entity_resolution/)

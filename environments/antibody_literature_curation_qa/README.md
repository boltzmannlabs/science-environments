# Antibody Literature Curation and Scientific QA

Environment for evaluating AI agents on evidence-grounded antibody record extraction from papers and patents (ABDataBench-style) and therapeutic antibody discovery decision reasoning (TxBench-Ab-style).

```text
antibody_literature_curation_qa/
├── README.md
├── ENVIRONMENT_SPEC.md
├── STATUS.md
├── MODELS_AND_TOOLS.md
├── tasks/<task_id>/task.md
├── config/tasks/<task_id>/<run_id>.json
├── runs/<task_id>/<run_id>/
├── results/<task_id>/<run_id>/
├── src/
├── scripts/
├── skills/
├── benchmark/
│   ├── definitions/<task_id>/reference.md
│   ├── reference_data/<task_id>/
│   └── evaluation/<task_id>/cross_run/
└── tests/
```

| Folder | Purpose |
|---|---|
| [tasks](tasks/README.md) | Scientific objectives, inputs and acceptance criteria (8 tasks) |
| [config](config/README.md) | Concise task/run configuration profiles |
| [runs](runs/README.md) | Execution metadata, original settings, inputs, code and logs |
| [results](results/README.md) | Reports, candidate outputs, metrics and provenance |
| [src](src/README.md) | Reusable implementation |
| [scripts](scripts/README.md) | Shared automation scripts |
| [skills](skills/README.md) | Reusable agent instructions |
| [benchmark](benchmark/README.md) | Reference definitions, source data and comparisons (8 definitions) |
| [tests](tests/README.md) | Environment structural and contract validation |

Use the same task ID and run ID across configuration, execution records and results. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the contract; [STATUS.md](STATUS.md) describes scientific coverage; [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes dependencies.

## Task Catalogue (8 Tasks)

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [task_001_abdatabench_paper_22field_record_extraction](tasks/task_001_abdatabench_paper_22field_record_extraction/task.md) | ABDataBench 22-Field Evidence-Grounded Antibody Record Extraction | [Reference](benchmark/definitions/task_001_abdatabench_paper_22field_record_extraction/reference.md) |
| [task_002_patent_sequence_and_claim_entity_resolution](tasks/task_002_patent_sequence_and_claim_entity_resolution/task.md) | Patent Sequence Listing (SEQ ID NO) and Clone-to-Claim Resolution | [Reference](benchmark/definitions/task_002_patent_sequence_and_claim_entity_resolution/reference.md) |
| [task_003_spr_bli_kinetics_and_avidity_audit](tasks/task_003_spr_bli_kinetics_and_avidity_audit/task.md) | SPR / BLI Binding Kinetics and Bivalent Avidity Artifact Audit | [Reference](benchmark/definitions/task_003_spr_bli_kinetics_and_avidity_audit/reference.md) |
| [task_004_assay_design_and_control_specification](tasks/task_004_assay_design_and_control_specification/task.md) | Therapeutic Antibody Assay Design and Control Specification | [Reference](benchmark/definitions/task_004_assay_design_and_control_specification/reference.md) |
| [task_005_txbench_hit_selection_and_derisking_decisions](tasks/task_005_txbench_hit_selection_and_derisking_decisions/task.md) | TxBench-Ab Multi-Assay Hit Selection and Candidate De-Risking | [Reference](benchmark/definitions/task_005_txbench_hit_selection_and_derisking_decisions/reference.md) |
| [task_006_cross_study_harmonization_and_provenance_mapping](tasks/task_006_cross_study_harmonization_and_provenance_mapping/task.md) | Cross-Study Antibody Data Harmonization and Provenance Mapping | [Reference](benchmark/definitions/task_006_cross_study_harmonization_and_provenance_mapping/reference.md) |
| [task_007_antibody_numbering_and_construct_verification](tasks/task_007_antibody_numbering_and_construct_verification/task.md) | Antibody Numbering Crosswalk (IMGT / Kabat / Chothia) and Construct Audit | [Reference](benchmark/definitions/task_007_antibody_numbering_and_construct_verification/reference.md) |
| [task_008_evidence_tier_and_overclaim_detection](tasks/task_008_evidence_tier_and_overclaim_detection/task.md) | Evidence-Tier Classification and Scientific Overclaim Detection | [Reference](benchmark/definitions/task_008_evidence_tier_and_overclaim_detection/reference.md) |

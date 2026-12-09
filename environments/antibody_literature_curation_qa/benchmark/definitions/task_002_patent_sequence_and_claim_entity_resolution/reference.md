# Benchmark: Patent Sequence Listing (SEQ ID NO) and Clone-to-Claim Resolution

**Task ID:** `task_002_patent_sequence_and_claim_entity_resolution`

**Task:** [Patent Sequence Listing (SEQ ID NO) and Clone-to-Claim Resolution](../../../tasks/task_002_patent_sequence_and_claim_entity_resolution/task.md)

## Target and Published Comparison Scope

**Domain context:** Patent intelligence and sequence-to-property curation. **Endpoint:** Paired-chain SEQ ID NO resolution accuracy and claim-scope precision.

**Published dataset / anchor scope:** ABDataBench patent subset + public USPTO/EPO antibody patents.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** GAIR-NLP, *ABDataBench* (EMNLP 2026); WIPO ST.26 sequence listing standard.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Patent curation standard | Exactness requirement | 100% residue-exact sequence pairing + explicit signal-peptide boundary |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_002_patent_sequence_and_claim_entity_resolution/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Any single-residue transcription error counts as a sequence extraction failure.

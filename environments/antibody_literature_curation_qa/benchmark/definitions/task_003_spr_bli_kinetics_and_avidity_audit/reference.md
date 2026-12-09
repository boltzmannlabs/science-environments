# Benchmark: SPR / BLI Binding Kinetics and Bivalent Avidity Artifact Audit

**Task ID:** `task_003_spr_bli_kinetics_and_avidity_audit`

**Task:** [SPR / BLI Binding Kinetics and Bivalent Avidity Artifact Audit](../../../tasks/task_003_spr_bli_kinetics_and_avidity_audit/task.md)

## Target and Published Comparison Scope

**Domain context:** Biophysical assay interpretation and kinetic QC. **Endpoint:** Deterministic audit accuracy (true monovalent Kd vs. apparent avidity EC50/Kd).

**Published dataset / anchor scope:** TxBench-Ab kinetics competency examples + curated SPR/BLI literature cases.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** TherapeuticsBench, *TxBench-Ab* (`benchmarks.bio/txbench-ab`, 2025/2026); `research/antibody_design/research-notes.md`.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| TxBench-Ab (2025/2026) | Agent pass rate | Top agent setups peak near ~53% overall, with framing/assay reasoning as primary failure mode |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_003_spr_bli_kinetics_and_avidity_audit/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Require explicit assay-geometry justification for every monovalent/avidity classification.

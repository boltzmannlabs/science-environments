# Benchmark: TxBench-Ab Multi-Assay Hit Selection and Candidate De-Risking

**Task ID:** `task_005_txbench_hit_selection_and_derisking_decisions`

**Task:** [TxBench-Ab Multi-Assay Hit Selection and Candidate De-Risking](../../../tasks/task_005_txbench_hit_selection_and_derisking_decisions/task.md)

## Target and Published Comparison Scope

**Domain context:** End-to-end therapeutic antibody pipeline decision-making. **Endpoint:** Deterministic go/no-go decision accuracy and evidence-grounded justification.

**Published dataset / anchor scope:** TxBench-Ab public examples + curated real-study progression cases (2025/2026).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** TherapeuticsBench, *TxBench-Ab* (`benchmarks.bio/txbench-ab`, 2025/2026).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| TxBench-Ab (2025/2026) | 100 evaluations | 6 public examples; full 100-task suite requires authorized access |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_005_txbench_hit_selection_and_derisking_decisions/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Use identical token/tool budgets when comparing agent harnesses.

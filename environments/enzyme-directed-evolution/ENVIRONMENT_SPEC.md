# Environment Specification: `enzyme-directed-evolution`

## 1. Purpose & Scope
Data-driven machine-learning-guided directed evolution (MLDE), zero-shot/few-shot DMS fitness ranking, epistatic multi-mutant extrapolation, and closed-loop active learning on experimental enzyme activity landscapes.

## 2. Core Principles
- **Capability-based tool selection:** Tasks specify required scientific capabilities, never hard-coded tool names (unless an explicit `tools_specified` ablation config is used). Agent Scientist selects appropriate tools from Boltzmann, ToolUniverse, or standard scientific Python libraries.
- **Anti-leakage boundary:** Held-out test labels, paper outcome tables, and benchmark reference winners live exclusively under `benchmark/reference_data/` and are never exposed to the tested agent during execution.
- **Provenance & honesty:** All tool invocations, job IDs, splits, and raw outputs must be logged in `jobs.json` and `observations.csv`. Never fabricate metrics or substitute zeros for missing evidence.

## 3. Required Workflow Stages

| Stage | Capability & Requirement | Expected Evidence |
| --- | --- | --- |
| 1. Prepare dataset & split | Verify parent sequence, DMS assay definition, train/query/held-out split boundaries, and leakage isolation. | `RUN_PLAN.json`, split checksums, and verified input manifest. |
| 2. Baseline / zero-shot scoring | Compute zero-shot or baseline sequence/structure fitness features using agent-selected predictors. | Baseline predictions CSV, method versions, and runtime provenance. |
| 3. Model training / surrogate fit | Fit supervised or semi-supervised surrogate models (with uncertainty where required) on permitted labeled training data only. | Trained model artifacts, CV/calibration metrics, and hyper-parameters. |
| 4. Epistatic / active-learning loop | Execute multi-round candidate acquisition or combinatorial extrapolation within the frozen query budget. | Round-by-round query log, acquisition scores, and oracle receipts. |
| 5. Final ranking & submission | Export ranked predictions or Pareto-selected variants, seal the submission, and record failures/resource usage. | `selection.csv`, `selection_seal.json`, `observations.csv`, `REPORT.md`, and `jobs.json`. |

## 4. Evaluation & Post-Training Contract
- Run-level evaluation follows the repository four-stage framework (`evaluation.json`: `hypothesis_generation`, `workflow_planning`, `workflow_execution`, `outcome`).
- Task manifests (`config/tasks/<task_id>/manifest.json`) track `source_group_id`, `split`, `verifier_id`, and `dataset_license` for leakage-free post-training.

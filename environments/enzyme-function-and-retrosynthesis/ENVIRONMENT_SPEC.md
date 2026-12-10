# Environment Specification: `enzyme-function-and-retrosynthesis`

## 1. Purpose & Scope
Hierarchical EC 1–4 annotation, promiscuous and orphan enzyme discovery, 3D active-site residue localization, forward/retro biocatalytic reaction prediction, and enzyme–reaction pairing.

## 2. Core Principles
- **Capability-based tool selection:** Tasks specify required scientific capabilities, never hard-coded tool names (unless an explicit `tools_specified` ablation config is used). Agent Scientist selects appropriate tools from Boltzmann, ToolUniverse, or standard scientific Python libraries.
- **Anti-leakage boundary:** Held-out test labels, paper outcome tables, and benchmark reference winners live exclusively under `benchmark/reference_data/` and are never exposed to the tested agent during execution.
- **Provenance & honesty:** All tool invocations, job IDs, splits, and raw outputs must be logged in `jobs.json` and `observations.csv`. Never fabricate metrics or substitute zeros for missing evidence.

## 3. Required Workflow Stages

| Stage | Capability & Requirement | Expected Evidence |
| --- | --- | --- |
| 1. Prepare queries & chemical states | Verify input protein sequences/structures or target molecule SMILES/InChI, split boundaries, and canonical chemical states. | `RUN_PLAN.json` and validated query manifest. |
| 2. Sequence / structure / reaction encoding | Extract sequence, 3D structural, or reaction-center representations using agent-selected capability tools. | Feature/alignment logs, Foldseek/structural search outputs, and atom-mapping checks. |
| 3. Annotation / route / pairing inference | Predict EC labels, catalytic-site residue masks, single/multi-step biocatalytic routes, or reaction-to-enzyme rankings. | Candidate predictions JSON/CSV, SMILES validity checks, and confidence scores. |
| 4. Consistency & chemical validation | Verify atom balance, SMILES/stereochemistry validity, multi-step precursor availability, and out-of-distribution integrity. | Validation ledger, stoichiometry/validity pass rates, and failure logs. |
| 5. Seal & report | Seal final predictions/routes and generate an evidence-cited summary without accessing held-out labels. | `selection.csv`, `selection_seal.json`, `observations.csv`, `REPORT.md`, and `jobs.json`. |

## 4. Evaluation & Post-Training Contract
- Run-level evaluation follows the repository four-stage framework (`evaluation.json`: `hypothesis_generation`, `workflow_planning`, `workflow_execution`, `outcome`).
- Task manifests (`config/tasks/<task_id>/manifest.json`) track `source_group_id`, `split`, `verifier_id`, and `dataset_license` for leakage-free post-training.

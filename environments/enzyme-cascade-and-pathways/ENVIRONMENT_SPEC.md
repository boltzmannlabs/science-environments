# Environment Specification: `enzyme-cascade-and-pathways`

## 1. Purpose & Scope
Multi-enzyme one-pot biocatalytic cascade ODE optimization, cofactor/phosphate recycling, pathway thermodynamics (Max-min Driving Force & Enzyme Cost Minimization), and enzyme-constrained genome-scale metabolic modeling (ecGEMs).

## 2. Core Principles
- **Capability-based tool selection:** Tasks specify required scientific capabilities, never hard-coded tool names (unless an explicit `tools_specified` ablation config is used). Agent Scientist selects appropriate tools from Boltzmann, ToolUniverse, or standard scientific Python libraries.
- **Anti-leakage boundary:** Held-out test labels, paper outcome tables, and benchmark reference winners live exclusively under `benchmark/reference_data/` and are never exposed to the tested agent during execution.
- **Provenance & honesty:** All tool invocations, job IDs, splits, and raw outputs must be logged in `jobs.json` and `observations.csv`. Never fabricate metrics or substitute zeros for missing evidence.

## 3. Required Workflow Stages

| Stage | Capability & Requirement | Expected Evidence |
| --- | --- | --- |
| 1. Prepare stoichiometry & bounds | Verify reaction stoichiometry, cofactor balances, physiological metabolite concentration bounds, and kinetic/proteome constraints. | `RUN_PLAN.json` and verified pathway/SBML manifest. |
| 2. Thermodynamic & stoichiometric audit | Compute reaction/pathway Gibbs energies (ΔG'°), Max-min Driving Force (MDF), or stoichiometric cofactor closure. | Thermodynamic profile CSV, bottleneck reactions, and covariance uncertainty. |
| 3. Kinetic / ecGEM parameterization | Parameterize enzyme kinetic constants (kcat, Km, Ki) or proteome mass budgets with uncertainty tracking. | Parameterized model/SBML, parameter provenance, and feasibility checks. |
| 4. Cascade / flux optimization | Optimize enzyme loading ratios, cofactor regeneration, ODE batch/flow conversion, or ecFBA flux under hard toxicity/proteome caps. | Optimization trajectories, Pareto fronts, flux control coefficients, and sensitivity sweeps. |
| 5. Seal & report | Verify mass/cofactor conservation, seal optimal operating conditions, and report trade-offs. | `selection.csv`, `selection_seal.json`, `observations.csv`, `REPORT.md`, and `jobs.json`. |

## 4. Evaluation & Post-Training Contract
- Run-level evaluation follows the repository four-stage framework (`evaluation.json`: `hypothesis_generation`, `workflow_planning`, `workflow_execution`, `outcome`).
- Task manifests (`config/tasks/<task_id>/manifest.json`) track `source_group_id`, `split`, `verifier_id`, and `dataset_license` for leakage-free post-training.

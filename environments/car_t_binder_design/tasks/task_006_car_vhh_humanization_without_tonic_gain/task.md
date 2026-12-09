# Task: task_006_car_vhh_humanization_without_tonic_gain

**Camelid VHH-CAR Humanization Without Inducing Surface Aggregation or Tonic Signaling**

## Description

Humanize a camelid VHH CAR binder to reduce anti-CAR humoral/cellular immunogenicity (which limits CAR-T persistence and re-dosing) while preserving FR2 hydrophilicity so humanization does not reintroduce scFv-like aggregation and tonic signaling.

## Target

**Domain Context:** Immunogenicity mitigation for camelid VHH-CAR therapies\
**Evaluated Property / Endpoint:** Humanness gain (OASis / germline %) + preserved FR2 solubility & zero tonic-patch regression\
**Molecular Format:** Camelid VHH -> humanized VHH CAR ectodomain\
**Primary Reference / Dataset:** NbBench / AbNatiV VHH humanness benchmarks + clinical VHH-CAR humanization cases\
**Objective:** Increase human IGHV3 germline identity without exposing hydrophobic FR2 patches

## Starting Inputs

- Load parental camelid VHH sequence/structure and antigen complex with protected CDR1–3 and FR2 hallmark positions.

## Design Constraints

- Never blindly revert camelid FR2 hydrophilic hallmark residues (positions 37, 44, 45, 47) to hydrophobic human VH equivalents without verifying solubility/aggregation impact.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Humanness & MHC-II | OASis / AbNatiV VHH nativeness + NetMHCIIpan epitope reduction | Quantifies immunogenicity de-risking. |
| Anti-tonic guard | Delta PSH/SAP hydrophobic patch (<=+5% vs. parent) & complex ipTM retention | Prevents creating tonic signaling. |

Source references: NbBench (arXiv 2024–2025); Ramon et al., *AbNatiV* (*Nat Mach Intell* 2024).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_006_car_vhh_humanization_without_tonic_gain/reference.md).

## Expected Output

**Format:** `car_binder_bundle`\
**Directory after execution:** `results/task_006_car_vhh_humanization_without_tonic_gain/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_006_car_vhh_humanization_without_tonic_gain/<run_id>/` and configuration under `config/tasks/task_006_car_vhh_humanization_without_tonic_gain/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Highlight the classic VHH-CAR failure mode: aggressive FR2 humanization exposes the former VL-packing hydrophobic patch, causing aggregation and CAR exhaustion.

## Repository traceability

- task_id: `task_006_car_vhh_humanization_without_tonic_gain`
- Environment: `car_t_binder_design`
- [Benchmark reference](../../benchmark/definitions/task_006_car_vhh_humanization_without_tonic_gain/reference.md)
- [Execution records](../../runs/task_006_car_vhh_humanization_without_tonic_gain/)

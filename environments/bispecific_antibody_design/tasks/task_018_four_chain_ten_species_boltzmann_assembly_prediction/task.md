# Task: task_018_four_chain_ten_species_boltzmann_assembly_prediction

**Four-Chain IgG (10-Species) Boltzmann Thermodynamic Assembly Prediction vs. LC-MS**

## Description

Compute interface free energies across all heavy-heavy (CH3) and heavy-light (VH–VL + CH1–CL) pairings of a four-chain co-expressed bispecific IgG (H1, H2, L1, L2) and apply a Boltzmann partition-function model to predict the equilibrium percentages of all 10 possible assembled IgG species against experimental intact/IdeS LC-MS measurements.

## Target

**Targets:** Complete 4-chain IgG combinatorial assembly space (H1H2L1L2 + 9 homodimer/mispaired species)\
**Format:** 10-species thermodynamic ensemble of 4-chain IgG1 bispecifics\
**Primary Reference / Dataset:** Published 4-chain bispecific LC-MS assembly datasets (e.g., orthogonal Fab + KiH/electrostatic steering co-expression panels)\
**Objective:** Predict exact % target bispecific (H1H2L1L2) and dominant mispaired contaminant species directly from interface energies

## Starting Inputs

- Load H1, H2, L1, L2 sequences, CH3 + Fab interface templates, chain expression ratios, and held-out LC-MS species tables.

## Design Constraints

- Enumerate and score all 10 combinatorial IgG species (or exact IdeS-resolved subunit distributions when intact LC-MS cannot resolve mass-isobaric H1H2L1L2 vs. H1H2L2L1).
- Declare effective temperature / energy-scaling parameter calibration on training complexes only; freeze before test evaluation.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Purity prediction | MAE (%) and signed Spearman rho for predicted % target H1H2L1L2 vs. LC-MS | Evaluated across multi-design panel. |
| 10-species distribution | Jensen-Shannon divergence & per-species MAE across all 10 assembly states | Tests whether dominant mispaired contaminants are correctly identified. |
| Stoichiometry sensitivity | Predicted purity shift across H1:H2:L1:L2 plasmid transfection ratios | Matches experimental chain-ratio titration trends. |

Source references: Lewis et al. (*Nat Biotechnol* 2014); Adimab (*mAbs* 2025); 4-chain intact/IdeS LC-MS thermodynamic assembly benchmarks.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_018_four_chain_ten_species_boltzmann_assembly_prediction/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_018_four_chain_ten_species_boltzmann_assembly_prediction/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_018_four_chain_ten_species_boltzmann_assembly_prediction/<run_id>/` and configuration under `config/tasks/task_018_four_chain_ten_species_boltzmann_assembly_prediction/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_018_four_chain_ten_species_boltzmann_assembly_prediction`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_018_four_chain_ten_species_boltzmann_assembly_prediction/reference.md)
- [Execution records](../../runs/task_018_four_chain_ten_species_boltzmann_assembly_prediction/)

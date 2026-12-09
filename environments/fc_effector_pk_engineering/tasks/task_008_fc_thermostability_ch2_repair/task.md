# Task: task_008_fc_thermostability_ch2_repair

**CH2 Domain Thermostability Repair for Effector-Engineered Fc Variants**

## Description

Design stabilizing CH2 substitutions (including engineered intradomain disulfides or hydrophobic-core packing edits) that rescue the thermal stability (Tm) loss commonly induced by ADCC- or FcRn-enhancing Fc mutations.

## Target

**Domain Context:** CMC stability rescue of engineered IgG1 Fc domains\
**Evaluated Property / Endpoint:** CH2 unfolding ddG / Tm recovery without disrupting engineered FcγR or FcRn activity\
**Molecular Format:** Engineered human IgG1 Fc\
**Primary Reference / Dataset:** Published CH2-stabilized Fc variants (e.g., R292C/V302C disulfide, L242C/K334C, ThermoMPNN/FoldX Fc stability panels)\
**Objective:** Recover CH2 Tm (>=65–70 deg C) while maintaining parent effector/FcRn mutations

## Starting Inputs

- Load destabilized parent Fc variants (e.g., YTE or S239D/A330L/I332E) with protected effector/FcRn residues.

## Design Constraints

- Protect declared effector/FcRn interface residues from reversion.
- Verify disulfide geometry (Cbeta–Cbeta distance, chi angles) if introducing engineered disulfides.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Stability gain | Predicted CH2 folding ddG (FoldX/Rosetta/ThermoMPNN) | Compared to destabilized parent and WT. |
| Function retention | Interface ddG shift at protected FcRn / FcγR site (<0.5 kcal/mol) | Ensures no functional loss. |

Source references: Gong et al. (*J Biol Chem* 2009) CH2 disulfide stabilization; Majumdar et al. (*mAbs* 2015) YTE stability.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_008_fc_thermostability_ch2_repair/reference.md).

## Expected Output

**Format:** `fc_engineering_bundle`\
**Directory after execution:** `results/task_008_fc_thermostability_ch2_repair/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_008_fc_thermostability_ch2_repair/<run_id>/` and configuration under `config/tasks/task_008_fc_thermostability_ch2_repair/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Flag any engineered disulfide that could complicate CHO expression or cause disulfide scrambling.

## Repository traceability

- task_id: `task_008_fc_thermostability_ch2_repair`
- Environment: `fc_effector_pk_engineering`
- [Benchmark reference](../../benchmark/definitions/task_008_fc_thermostability_ch2_repair/reference.md)
- [Execution records](../../runs/task_008_fc_thermostability_ch2_repair/)

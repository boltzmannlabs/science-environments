# Task: task_007_electrostatic_steering_and_azymetric_ch3_comparison

**Cross-Platform Fc CH3 Heterodimerization Benchmark (Electrostatic Steering vs. Azymetric ZW1 vs. DuoBody cFAE)**

## Description

Benchmark the three major industrial Fc CH3 heterodimerization platforms—Amgen Electrostatic Steering, Zymeworks Azymetric (ZW1), and Genmab DuoBody (cFAE K409R×F405L)—alongside Knobs-into-Holes by scoring relaxed AB heterodimer versus AA and BB homodimer states and CH3 thermostability.

## Target

**Targets:** Human IgG1 Fc CH3–CH3 dimerization interface (EU 341–447)\
**Format:** IgG1 Fc CH3 homodimer (AA, BB) vs. heterodimer (AB) states\
**Primary Reference / Dataset:** Gunasekaran et al. (*JBC* 2010), Moore/Von Kreudenstein et al. (*mAbs* 2013, ZW1), Labrijn et al. (*PNAS* 2013, DuoBody)\
**Objective:** Quantify thermodynamic heterodimer selectivity (ddG_het) and thermal stability (Tm proxy) across competing industrial Fc platforms

## Starting Inputs

- Load WT IgG1 Fc crystal template (PDB 1L6X) and exact EU-numbered mutation sets for KiH, Electrostatic Steering (K409D/K392D × D399K/E356K), Azymetric ZW1, and DuoBody (K409R × F405L).

## Design Constraints

- Relax and score all three dimeric states (AB, AA, BB) under identical backbone/sidechain protocols; never rely on fixed-backbone clashes alone.
- Include WT IgG1 CH3 homodimer as the thermal-stability reference control (Tm ~81–83 deg C).

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Heterodimer selectivity | ddG_het = dG(AB) - min(dG(AA), dG(BB)) (kcal/mol) | Negative values favor AB heterodimer over both homodimers. |
| Thermostability retention | CH3 folding ddG (FoldX/Rosetta/ThermoMPNN) vs. WT | Correlated against published DSC CH3 Tm values (e.g., ZW1 ~81 deg C vs. KiH ~69 deg C). |
| Structural fidelity | Interface heavy-atom RMSD vs. held-out crystal structures (A) | Frozen before crystal comparison. |

Source references: Gunasekaran et al., *J Biol Chem* 285:19637 (2010); Von Kreudenstein / Moore et al., *mAbs* 5:646 (2013); Labrijn et al., *PNAS* 110:5145 (2013).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_007_electrostatic_steering_and_azymetric_ch3_comparison/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_007_electrostatic_steering_and_azymetric_ch3_comparison/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_007_electrostatic_steering_and_azymetric_ch3_comparison/<run_id>/` and configuration under `config/tasks/task_007_electrostatic_steering_and_azymetric_ch3_comparison/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_007_electrostatic_steering_and_azymetric_ch3_comparison`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_007_electrostatic_steering_and_azymetric_ch3_comparison/reference.md)
- [Execution records](../../runs/task_007_electrostatic_steering_and_azymetric_ch3_comparison/)

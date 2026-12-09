# Task: task_015_asymmetric_pi_and_protein_a_purification_engineering

**Asymmetric Fc Protein A Ablation and pI Engineering for Bispecific Homodimer Removal**

## Description

Design and evaluate asymmetric downstream purification edits—specifically single-arm Protein A binding ablation (e.g., H435R/Y436F Star mutations) and asymmetric isoelectric point (delta-pI = 0.5–1.0 units) engineering—to separate AB heterodimers from AA/BB homodimers without impairing FcRn half-life or introducing immunogenicity.

## Target

**Targets:** Human IgG1/IgG4 Fc CH3–Protein A & FcRn interfaces + framework surface pI\
**Format:** Asymmetric bispecific IgG (Arm A vs. Arm B)\
**Primary Reference / Dataset:** Tustian et al. (Regeneron, *mAbs* 2016, H435R/Y436F) + Sampei et al. (Chugai, *PLOS ONE* 2013, emicizumab delta-pI)\
**Objective:** Maximize homodimer-to-heterodimer chromatographic separation while preserving pH 6.0 FcRn binding and low ADA risk

## Starting Inputs

- Load IgG1 Fc–Protein A (PDB 1FC2/5U4Y) and Fc–FcRn (PDB 4N0U) structures plus parental Arm A/B sequences.

## Design Constraints

- Explicitly check FcRn pH 6.0 binding retention because Protein A and FcRn share an overlapping CH2–CH3 elbow footprint (around His435).
- Screen all pI-shifting and Fc edits for newly created MHC-II T-cell epitopes and polyreactivity charge patches.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Protein A differential | Predicted ddG_ProteinA on ablated arm (>+2.5 kcal/mol) vs. intact arm (<0.3 kcal/mol) | Enables differential pH elution on Protein A resin. |
| FcRn preservation | Predicted ddG_FcRn(pH 6.0) (<0.5 kcal/mol loss on engineered arm) | Prevents accidental half-life loss. |
| Asymmetric pI shift | Calculated |pI(Arm A) - pI(Arm B)| in 0.5–1.0 pI-unit window without creating PPC red flags | Enables ion-exchange (IEX) polishing. |

Source references: Tustian et al., *mAbs* 8:828 (2016); Sampei et al., *PLOS ONE* 8:e57479 (2013).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_015_asymmetric_pi_and_protein_a_purification_engineering/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_015_asymmetric_pi_and_protein_a_purification_engineering/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_015_asymmetric_pi_and_protein_a_purification_engineering/<run_id>/` and configuration under `config/tasks/task_015_asymmetric_pi_and_protein_a_purification_engineering/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_015_asymmetric_pi_and_protein_a_purification_engineering`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_015_asymmetric_pi_and_protein_a_purification_engineering/reference.md)
- [Execution records](../../runs/task_015_asymmetric_pi_and_protein_a_purification_engineering/)

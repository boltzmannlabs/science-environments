# Reference Data (Evaluator-Only): TASK-015

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Wang et al. (2026), *"MAPLE"*, *Chem. Sci.*, DOI: `10.1039/d6sc01279e`.
- **Target / Dataset:** Whole-enzyme `[4+2]` cycloaddition Diels–Alderase pockets (`endo` vs `exo` pathways).
- **In Silico Metrics & Acceptance Thresholds:** Exact `1` imaginary TS frequency + IRC connection, forming C–C TS distances `2.0–2.2 Å`, MLFF barrier error `<= 1.5 kcal/mol` vs QM/MM, `|ΔΔG‡_endo_vs_exo| >= 1.5–2.0 kcal/mol`, active-site RMSD `< 1.0 Å`.

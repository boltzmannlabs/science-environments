# Benchmark definition — TASK-001 (Multicopper laccase turnover optimization)

- **Task definition:** [TASK-001](../../tasks/TASK-001-multicopper-laccase-turnover-optimization/task.md)
- **Target:** `baLAC` from *Bacillus aryabhattai* TCCC11368 (`498 aa`, native 4-copper T1 + TNC centre)
- **Reaction & operating conditions:** ABTS oxidation (`1.25–12.5 mM`) coupled to `O2` reduction to `H2O` at `pH 5.0` and `80 °C` (`353.15 K`)
- **Required evaluation gates:**
  1. Canonical sequence identity, single-substitution compliance, and protection of all copper-coordinating residues.
  2. Complete 4-copper holo structure and validated WT copper-site chemistry/parameterization before mutant MD.
  3. Matched WT + variant assessment covering kinetics, thermostability, solubility, copper-site integrity, and uncertainty.
  4. Fail-closed qualification: unvalidated or blocked chemical models cannot promote candidates.

# Benchmark definition — TASK-005 (Binuclear copper tyrosinase thermostability)

- **Task definition:** [TASK-005](../../tasks/TASK-005-binuclear-copper-tyrosinase-thermostability/task.md)
- **Target:** MelC2 tyrosinase from *Streptomyces cyaneofuscatus* Ms1 (`ATX68182.1`, `276 aa`, binuclear CU1 copper site) with MelC1 metallochaperone (`ATX68183.1`, `136 aa`)
- **Reaction & operating conditions:** Monophenol hydroxylation followed by oxidation of the resulting o-diphenol to an o-quinone (reference chemistry); no pH/temperature conditioned experimental gate — ThermoMPNN folding ΔΔG is the only conditioned endpoint
- **Required evaluation gates:**
  1. Canonical parent identity (nucleotide `MF288894.1` → proteins `ATX68182.1`/`ATX68183.1`, translations verified, residue map `melc2 → 2ZWD → mol`).
  2. Matched parent + variant scored on identical structure replicates, metal state and ΔΔG sign convention.
  3. Preservation gates: Cu-ligand retention (H38/H54/H63/H181/H191/H195/H217/H231/H266), MelC1 maturation interface (8 Å from Caddie/Cu501), pocket accessibility (±2 second-shell).
  4. Eligibility: single-substitution variants only; multi-mutant combinations rebuilt and independently evaluated (not performed this run); no no-op entries; no reported optimized variants used.

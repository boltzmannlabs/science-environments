# Benchmark: Reference VHH affinity maturation with matched controls

**Task ID:** `task_004_reference_vhh_affinity_maturation`

**Task:** [Reference VHH affinity maturation with matched controls](../../../tasks/task_004_reference_vhh_affinity_maturation/task.md)

## Published results and reference scope

- **Source:** Ab-SELDON, J Chem Inf Model (2026), https://doi.org/10.1021/acs.jcim.5c01924; released optimization data https://doi.org/10.5281/zenodo.15803983  
  Released VHH optimization data with measured outcomes; used here as source-identity reference, not as a precomputed candidate table
- **Source:** Design of nanobody-based bispecific constructs by in silico affinity maturation and umbrella sampling simulations, Comput Struct Biotechnol J (2023), https://doi.org/10.1016/j.csbj.2022.12.021  
  Documented maturation precedents E50M/T53F and Y31W/Y108W; PDB 5M2J and 4GRW complexes
- **Method:** AB-Bind / PRODIGY-style interface ddG and affinity estimation, https://pmc.ncbi.nlm.nih.gov/articles/PMC4815335/  
  Interface-energy endpoints must retain units, score function and partner selections; PRODIGY Kd estimates are separate from measured values

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_004_reference_vhh_affinity_maturation/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_004_reference_vhh_affinity_maturation/cross_run/`, each with its own metric definitions and provenance.

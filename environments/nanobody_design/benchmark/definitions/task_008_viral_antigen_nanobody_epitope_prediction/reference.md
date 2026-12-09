# Benchmark: Viral antigen-nanobody epitope prediction benchmark (Boltz-2, Chai-1, AlphaFold3)

**Task ID:** `task_008_viral_antigen_nanobody_epitope_prediction`

**Task:** [Viral antigen-nanobody epitope prediction benchmark (Boltz-2, Chai-1, AlphaFold3)](../../../tasks/task_008_viral_antigen_nanobody_epitope_prediction/task.md)

## Published results and reference scope

- **Source:** Benchmarking Machine Learning Models for Viral Nanobody Epitope Prediction, J Chem Inf Model (2026), https://pubs.acs.org/doi/10.1021/acs.jcim.6c02430  
  40 unique nanobody-viral antigen complexes deposited post-AF3 training cutoff; AF3 success rate 33% single seed rising to 65% with 100 seeds, Boltz-2 18%, Chai-1 30%; interface DockQ >0.23 defines success; strict ipTM cutoff of 0.8 or combination ipTM≥0.6 with CDR3 loop pLDDT≥60 reliably excludes incorrect predictions; N-glycosylation and antigen multimeric state decisive for epitope success; VEEV-neutralizing nanobody library ranking and CC3 broadly neutralizing nanobody epitope mapping across alphavirus homologs.
- **Method:** Boltz-2, Chai-1, AlphaFold3 structure prediction lineage  
  Predicted complex structures with interface confidence metrics (ipTM, pLDDT); DockQ-based success criterion; per-seed sampling for AF3.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_008_viral_antigen_nanobody_epitope_prediction/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_008_viral_antigen_nanobody_epitope_prediction/cross_run/`, each with its own metric definitions and provenance.

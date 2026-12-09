# Benchmark: VHH-Fc developability prediction from large-scale IgG cross-format training

**Task ID:** `task_008_vhh_fc_developability_prediction`

**Task:** [VHH-Fc developability prediction from large-scale IgG cross-format training](../../../tasks/task_008_vhh_fc_developability_prediction/task.md)

## Published results and reference scope

- **Source:** Predicting VHH-Fc Developability from Large-Scale IgG Data, bioRxiv 2026.08.18.745296 (2026), https://doi.org/10.1101/2026.08.18.745296  
  GDPa5: 160-member VHH-Fc library selected from PLAbDAb-nano using farthest-point sampling; profiled across 10 biophysical assays on PROPHET-Ab platform (SEC % monomer, HIC RT, SMAC RT, HAC RT, AC-SINS in PBS pH 7.4 and 20 mM Histidine pH 6.0, polyreactivity against CHO cell lysate/ovalbumin/baculovirus particles, nanoDSF Tm1/Tm2); cross-format models trained on 559 IgGs (GDPa1 n=246, GDPa3 n=80, proprietary n=288) outperformed intra-format models trained on GDPa5 alone; advantage driven by larger scale of standardized IgG data rather than format; hierarchical clustering revealed three main clusters; 90% threshold of developability properties from clinical antibodies (Jain et al. 2017) used for sufficient developability.
- **Method:** PROPHET-Ab high-throughput biophysical assay panel + machine learning regression  
  10-assay biophysical profiling (SEC, HIC, SMAC, HAC, AC-SINS, polyreactivity, nanoDSF); cross-format vs intra-format model comparison; hierarchical clustering of assay results; feature importance analysis.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_008_vhh_fc_developability_prediction/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_008_vhh_fc_developability_prediction/cross_run/`, each with its own metric definitions and provenance.

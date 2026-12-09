# Benchmark: Influenza HA stem epitope-targeted VHH design with cross-target specificity comparison

**Task ID:** `task_002_influenza_ha_epitope_targeted_vhh_design`

**Task:** [Influenza HA stem epitope-targeted VHH design with cross-target specificity comparison](../../../tasks/task_002_influenza_ha_epitope_targeted_vhh_design/task.md)

## Published results and reference scope

- **Source:** Atomically accurate de novo design of antibodies with RFdiffusion, Rocklin et al., Nature 641, 523-530 (2025), https://doi.org/10.1038/s41586-025-08833-4; Extended Data Fig. 3b,c; Methods 6.3, 6.5, Tables 5-6  
  HA campaign: 5VLI epitope B521/B545/B552; best SPR KD 78 nM (insect-cell monomeric HA), other binders 546/698/790 nM; published success rates RF2 hotspot-proportion-1 11.5%, 0.1 7.5%, 0 3.5%, AF3 5.0%; cross-target normalized pAE-positive fractions (RF2 pAE <10 A positive)
- **Environment precedent:** monoclonal_antibody_design task_006_vhh_ha_rsv_fixed_framework_design  
  Same antigen pair and framework; CDR1 26-35, CDR2 55-60, CDR3 102-117; workflow values kept separate from published values

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_002_influenza_ha_epitope_targeted_vhh_design/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_002_influenza_ha_epitope_targeted_vhh_design/cross_run/`, each with its own metric definitions and provenance.

# Benchmark: RSV fusion site III epitope-targeted de novo VHH design

**Task ID:** `task_001_rsv_site3_epitope_targeted_vhh_design`

**Task:** [RSV fusion site III epitope-targeted de novo VHH design](../../../tasks/task_001_rsv_site3_epitope_targeted_vhh_design/task.md)

## Published results and reference scope

- **Source:** Atomically accurate de novo design of antibodies with RFdiffusion, Nature 649, 183-193 (2026), https://doi.org/10.1038/s41586-025-09721-5; open text PMC10983868  
  RSV site III campaign: 9000 yeast-display designs; best SPR KD 1.4 uM; RF2 design-consistency Ca RMSD <2 A and interaction pAE <10 A joint filter; AF3 whole-complex Ca RMSD <5 A and ipTM >0.5 alternative filter; 200 backbones x 8 ProteinMPNN sequences per backbone
- **Method:** RFantibody / fine-tuned RFdiffusion antibody design lineage, https://github.com/RosettaCommons/RFantibody  
  Fine-tuned antibody RFdiffusion is required for hotspot targeting and framework recapitulation; vanilla RFdiffusion is significantly worse for VHHs (Extended Data Fig. 1)

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_001_rsv_site3_epitope_targeted_vhh_design/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_001_rsv_site3_epitope_targeted_vhh_design/cross_run/`, each with its own metric definitions and provenance.

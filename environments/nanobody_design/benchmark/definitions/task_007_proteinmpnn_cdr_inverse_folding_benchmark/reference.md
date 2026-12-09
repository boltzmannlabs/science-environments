# Benchmark: ProteinMPNN CDR inverse folding recovery benchmark on VHH panel

**Task ID:** `task_007_proteinmpnn_cdr_inverse_folding_benchmark`

**Task:** [ProteinMPNN CDR inverse folding recovery benchmark on VHH panel](../../../tasks/task_007_proteinmpnn_cdr_inverse_folding_benchmark/task.md)

## Published results and reference scope

- **Source:** Benchmarking inverse folding models for antibody CDR sequence design, PLoS One 20(6): e0324566 (2025), https://doi.org/10.1371/journal.pone.0324566  
  Curated 61 VHH and 203 Fab structures from SAbDab (<3.5Å resolution, 95% sequence identity cutoff); ProteinMPNN and ESM-IF struggle with antibody-specific nuances; LM-Design demonstrates adaptability across VHH antibodies with highest recovery and similarity scores across all CDR regions; AntiFold superior for Fab but reduced efficacy for VHH due to training data bias; recovery rates measured by sequence similarity and amino acid recovery for CDRH1, CDRH2, CDRH3 separately.
- **Method:** ProteinMPNN, ESM-IF, AntiFold, LM-Design model lineage  
  Backbone-conditioned sequence design with declared sampling temperature and sequences-per-backbone budget; recovery rate and sequence similarity metrics per CDR region.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_007_proteinmpnn_cdr_inverse_folding_benchmark/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_007_proteinmpnn_cdr_inverse_folding_benchmark/cross_run/`, each with its own metric definitions and provenance.

# Benchmark: Fixed-framework CDRH3 de novo redesign against a declared epitope

**Task ID:** `task_003_cdrh3_fixed_framework_de_novo_redesign`

**Task:** [Fixed-framework CDRH3 de novo redesign against a declared epitope](../../../tasks/task_003_cdrh3_fixed_framework_de_novo_redesign/task.md)

## Published results and reference scope

- **Source:** Atomically accurate de novo design of antibodies with RFdiffusion, Nature 649 (2026), Methods 6.2, 6.5, 6.7  
  Framework sequence and structure held fixed; ProteinMPNN designs CDR residues only in target context; fine-tuned RoseTTAFold2 filtering; OASis Identity humanness with >=10% relaxed peptide subject prevalence and 400 therapeutic-CDR controls
- **Method:** ProteinMPNN, https://github.com/dauparas/ProteinMPNN  
  Backbone-conditioned CDR sequence design with declared sampling temperature and sequences-per-backbone budget

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_003_cdrh3_fixed_framework_de_novo_redesign/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_003_cdrh3_fixed_framework_de_novo_redesign/cross_run/`, each with its own metric definitions and provenance.

# Benchmark: AI-assisted antibody-to-intrabody conversion pipeline benchmark

**Task ID:** `task_016_intrabody_conversion_pipeline_benchmark`

**Task:** [AI-assisted antibody-to-intrabody conversion pipeline benchmark](../../../tasks/task_016_intrabody_conversion_pipeline_benchmark/task.md)

## Published results and reference scope

- **Source:** AI-assisted protein design to rapidly convert antibody sequences to intrabodies targeting diverse peptides and histone modifications, Sci Adv (2025), https://pmc.ncbi.nlm.nih.gov/articles/PMC12758555/  
  Pipeline integrating antibody domain annotation (ANARCI), AlphaFold2 (via LocalColabFold + MMseqs2) and ProteinMPNN with live-cell screening; framework regions optimized while CDR-proximal regions held fixed; successfully converted 19 of 26 antibody sequences into functional scFv intrabodies including a panel targeting diverse histone modifications for chromatin imaging; 18 of the 19 had failed conversion by the standard approach; M2 anti-FLAG scFv run produced 15 designs with considerably improved pLDDT scores vs original and loop-grafted versions; AlphaFold2-predicted structures of designs closely matched the original model.
- **Source:** BPS2025 - Enhancing antibody design using RFdiffusion and ProteinMPNN for novel intrabody generation, Biophys J (2025), https://doi.org/10.1016/j.bpj.2024.01924-6  
  RFdiffusion and ProteinMPNN assessed for recapitulating CDRs of an experimentally validated intracellular antibody against SARS-CoV-2 nucleocapsid protein; RFdiffusion regenerates CDR loop structures against bound epitope with relatively low RMSD; ProteinMPNN generates significantly different CDR sequences from wild-type with most positions heterogeneous; consensus designs yield potential different binding modes vs original intrabody.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_016_intrabody_conversion_pipeline_benchmark/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_016_intrabody_conversion_pipeline_benchmark/cross_run/`, each with its own metric definitions and provenance.

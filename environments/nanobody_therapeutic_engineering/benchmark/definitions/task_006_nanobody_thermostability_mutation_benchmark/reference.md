# Benchmark: Nanobody thermostability mutation effect prediction benchmark

**Task ID:** `task_006_nanobody_thermostability_mutation_benchmark`

**Task:** [Nanobody thermostability mutation effect prediction benchmark](../../../tasks/task_006_nanobody_thermostability_mutation_benchmark/task.md)

## Published results and reference scope

- **Source:** Increasing the melting temperature of VHH with the in silico free energy score, Tomimoto, Yamazaki & Shirai, Sci Rep 13, 4922 (2023), https://doi.org/10.1038/s41598-023-32022-8  
  VHH melting-temperature increase via in silico free-energy scoring; demonstrates computational thermostability engineering specific to VHH scaffolds; ΔTm prediction and validation against experimentally measured mutants.
- **Source:** NanoMelt: Prediction of protein biophysical traits from limited data, PMC11730357 (2024), https://pmc.ncbi.nlm.nih.gov/articles/PMC11730357/  
  Curated dataset of 640 unique nanobody sequences with experimentally measured Tm values (range 26.6–98.2°C); ensemble learning with sequence embeddings; Pearson 0.853, Spearman 0.832, MAE 4.1°C on nested cross-validation; external validation Pearson 0.751, MAE 4.8°C; dataset freely available and webserver at www-cohsoftware.ch.cam.ac.uk.
- **Source:** TEMPO: nanobody melting temperature estimation using protein embeddings, Alvarez & Dean, Sci Rep 14, 7010 (2024), https://doi.org/10.1038/s41598-024-70101-6  
  Nanobody Tm regression using ESM-2 and other PLM embeddings; NbThermo dataset (548 nanobodies) combined with in-house curated data (166 sequences); 80:20 train/validation split; transfer learning from general protein language models to nanobody-specific Tm prediction.
- **Source:** NbThermo: a database for nanobody thermostability, Huang & Lin, Database (2024), https://github.com/Valdes-Tresanco-MS/NbThermo  
  First dedicated nanobody thermostability database; 548 nanobody sequences with experimentally measured Tm values, sequences, 3D structures, organism source, antigen targets, and CDR annotations; Tm measured by nanoDSF, DSF with SYPRO Orange, DSC, CD + refolding, and other methods.
- **Source:** Benchmarking inverse folding models for antibody CDR sequence design, PLoS One 20(6): e0324566 (2025), https://doi.org/10.1371/journal.pone.0324566  
  SKEMPI2 database contains curated set of experimentally determined changes in binding free energy (ΔΔG) for protein mutations; two antibody-antigen complexes from SKEMPI2 with >20 mutation data points each; Deep Mutational Scanning datasets provide comprehensive mutational landscapes for specific antibodies with corresponding binding affinity measurements via high-throughput screening.
- **Method:** ProteinMPNN, ESM-IF, FoldX, Rosetta ddG predictors, NanoMelt, TEMPO lineage  
  Mutation effect prediction with ΔΔG or ΔTm outputs; correlation with experimental measurements; per-mutation error analysis; ensemble and embedding-based regression.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_006_nanobody_thermostability_mutation_benchmark/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_006_nanobody_thermostability_mutation_benchmark/cross_run/`, each with its own metric definitions and provenance.

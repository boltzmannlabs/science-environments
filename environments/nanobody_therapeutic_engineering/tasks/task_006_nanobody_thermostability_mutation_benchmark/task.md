# Task: task_006_nanobody_thermostability_mutation_benchmark

**Nanobody thermostability mutation effect prediction benchmark**

## Description

Predict the effect of single-point mutations on nanobody thermal stability (ΔTm) using structure-aware and sequence-based methods; evaluate against SKEMPI2 and deep mutational scanning datasets for VHH antibodies.

## Target and references

- SKEMPI2 antibody mutation datasets (n≥20 per complex)
- Deep Mutational Scanning datasets for VHH antibodies with measured binding/thermal stability
- declared mutation positions and wild-type/mutant sequences

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Compute ΔΔG or ΔTm predictions per mutation; report correlation coefficients and per-mutation errors against experimental values; compare structure-aware vs sequence-only methods; retain dataset version and predictor checkpoint provenance.

## Published and methodological sources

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

Source papers and benchmark values remain separate from newly computed measurements. Numeric reference values, measured outcomes and unavailable endpoints retain their distinct labels.

## Design constraints

- Use only the declared target structures, reference binders, frameworks and linkers; record exact input snapshots or immutable references with checksums.
- Preserve declared protected positions (framework sequences, internal backbone geometry, flanking CDRs) and record every permitted edit with its trace.
- Declare generation budget, property definitions, comparison panel and selection rule before inspecting results.
- Keep source-era numerical references separate from recalculated values; an alternative screening route receives its own metric definitions and comparison label.
- Freeze generated outputs before an independent evaluator performs later comparisons.
- Do not consult prior designed candidate libraries, historical rankings or precomputed outcome tables during generation or selection.
- Run long calculations in a persistent session with logging enabled and record how to attach to it.

## Computational tool capabilities

Choose suitable available capabilities independently. If a required capability is missing, use an appropriate open-source implementation and execute the calculation. Record actual methods and versions in the output.

| Stage | Capability | Expected evidence |
| --- | --- | --- |
| 1. Prepare inputs | Retrieve declared structures, reference binders and frameworks; verify chain and residue mappings. | Sequences, coordinates, preparation records and input hashes. |
| 2. Generate candidates | Produce construct candidates within the declared architecture and edit constraints. | Candidate sequences/structures, edit traces and generation settings. |
| 3. Check design validity | Verify permitted edits, protected positions and sequence-structure correspondence. | Validity decisions and reasons for exclusions. |
| 4. Predict properties | Calculate the task's declared property endpoints with named methods. | Candidate-level outputs, units/scales, conditions and missing-result status. |
| 5. Compare and report | Apply the predeclared ranking rule against matched controls. | Complete predictions, shortlist, exclusions and unresolved calculations. |

## Evaluation metrics

Execute the task's declared property endpoints with named methods, retaining units, score scales, sign conventions, partner selections and structure hashes. Report distributions separately per antigen/format where applicable, with sample counts and individual observations. Pooled summaries stay distinct from candidate-level results. Methods whose published observables cannot be reproduced receive their own comparison label rather than a substituted value.

## Expected output

**Format:** `nanobody_design_bundle`
**Directory:** `results/task_006_nanobody_thermostability_mutation_benchmark/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_006_nanobody_thermostability_mutation_benchmark`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_006_nanobody_thermostability_mutation_benchmark/reference.md)
- [Execution records](../../runs/task_006_nanobody_thermostability_mutation_benchmark/)

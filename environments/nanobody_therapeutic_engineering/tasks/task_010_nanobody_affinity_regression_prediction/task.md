# Task: task_010_nanobody_affinity_regression_prediction

**Nanobody affinity regression prediction from sequence (Spearman/R2/RMSE/MAE)**

## Description

Predict continuous nanobody-antigen binding scores from sequence using frozen language-model embeddings or fine-tuned models; evaluate regression performance with stratified splits on the MOQA-derived affinity dataset and report per-model correlation and error metrics.

## Target and references

- MOQA-derived nanobody affinity dataset with enrichment-based binding scores
- declared split protocol (clustering-based + stratified binned sampling)
- declared model set (frozen PLM embeddings and fine-tuned variants)

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Train/evaluate affinity regression per model; report Spearman, R2, RMSE, MAE with split provenance; compare frozen vs fine-tuned settings; retain dataset version and model checkpoints.

## Published and methodological sources

- **Source:** NbBench: Benchmarking Language Models for Comprehensive Nanobody Tasks, Mach. Learn.: Sci. Technol. 6, 040502 (2025), https://doi.org/10.1088/2632-2153/ae20ec  
  Affinity task: VHH affinity prediction estimates antigen-binding strength from amino acid sequence as regression; data from deep sequencing of phage-displayed nanobody libraries across multiple selection rounds; binding scores computed from relative enrichment of sequences between non-specifically bound and eluted phages in round 4; splits Affinity-seq 8,888/1,302/2,547 and Affinity-score 8,915/1,274/2,548; metrics Spearman, R2, RMSE, MAE; regression tasks proved extremely challenging: best affinity Spearman below 0.20 (IgBert); thermostability highest Spearman ~0.59 (AntiBERTa2-CSSP); no single model consistently outperforms others across all tasks; MMseqs2 70% identity clustering splits with stratified sampling on binned targets for regression tasks.
- **Method:** Frozen/fine-tuned language model embeddings + regression heads  
  Stratified train/val/test splits; Spearman, R2, RMSE, MAE per model; frozen vs fine-tuned comparison.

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
**Directory:** `results/task_010_nanobody_affinity_regression_prediction/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_010_nanobody_affinity_regression_prediction`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_010_nanobody_affinity_regression_prediction/reference.md)
- [Execution records](../../runs/task_010_nanobody_affinity_regression_prediction/)

# Task: task_011_nanobody_paratope_prediction_benchmark

**Nanobody paratope prediction from sequence (token-level binary classification)**

## Description

Predict which nanobody residues form the paratope (antigen-binding interface) as token-level binary classification; evaluate AUROC/AUPRC on the SAbDab-derived paratope dataset with per-model metrics.

## Target and references

- SAbDab-derived nanobody-antigen complexes with annotated paratope residues
- declared train/val/test splits
- declared model set and classification head configuration

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Predict paratope residues per sequence; compute AUROC, AUPRC, F1 overall and per-CDR-region; report per-model tables; retain annotation source and split provenance.

## Published and methodological sources

- **Source:** NbBench: Benchmarking Language Models for Comprehensive Nanobody Tasks, Mach. Learn.: Sci. Technol. 6, 040502 (2025)  
  Paratope task: identifies which residues in the nanobody are directly involved in antigen binding as sequence labeling; binary label per residue; dataset 851/139/240 train/val/test from SAbDab; metrics AUROC, AUPRC, accuracy, precision, recall, F1; biological impact: paratope insight supports rational nanobody engineering such as affinity improvement via site-directed mutagenesis or redesigning specific binding loops.
- **Method:** Sequence-level protein/antibody language models + token classification heads  
  Per-residue binary labels; AUROC/AUPRC/F1; CDR vs framework breakdown where annotations available.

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
**Directory:** `results/task_011_nanobody_paratope_prediction_benchmark/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_011_nanobody_paratope_prediction_benchmark`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_011_nanobody_paratope_prediction_benchmark/reference.md)
- [Execution records](../../runs/task_011_nanobody_paratope_prediction_benchmark/)

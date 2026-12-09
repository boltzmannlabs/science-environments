# Task: task_010_nanobody_thermostability_prediction

**Nanobody melting temperature (Tm) prediction from sequence**

## Description

Predict nanobody thermal stability (Tm) from sequence using ESM-2 and other protein language models; evaluate regression performance on NbThermo benchmark dataset and compare against sequence-only vs structure-aware predictors.

## Target and references

- NbThermo benchmark dataset with measured Tm values
- pre-trained language model weights (ESM-2, ProtBert, AbLang2)
- declared train/test split and evaluation metrics

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Compute Tm predictions per sequence; report regression metrics (correlation, MSE, MAE) per model; compare sequence-only vs structure-aware approaches; retain dataset version and model checkpoint provenance.

## Published and methodological sources

- **Source:** TEMPRO: nanobody melting temperature estimation model using transfer learning and protein language models, Sci Rep 14, 7010 (2024), https://doi.org/10.1038/s41598-024-70101-6  
  NbThermo dataset with experimentally measured Tm values for nanobody sequences; pre-trained ESM_15B parameter performs best prediction in estimating Tm of nanobody sequences not included in training; transfer learning from general protein language models to nanobody-specific Tm prediction; correlation coefficient and regression metrics reported for held-out test sets.
- **Method:** ESM-2, ProtBert, AbLang2 protein language model lineage  
  Sequence embedding + regression head for Tm prediction; retains correlation coefficient, MSE and per-sample prediction errors; structure-aware vs sequence-only comparison.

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
**Directory:** `results/task_010_nanobody_thermostability_prediction/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_010_nanobody_thermostability_prediction`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_010_nanobody_thermostability_prediction/reference.md)
- [Execution records](../../runs/task_010_nanobody_thermostability_prediction/)

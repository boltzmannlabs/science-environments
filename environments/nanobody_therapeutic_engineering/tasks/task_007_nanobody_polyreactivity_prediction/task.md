# Task: task_007_nanobody_polyreactivity_prediction

**Nanobody polyreactivity prediction from sequence and structure**

## Description

Predict nanobody polyreactivity (non-specific binding) using sequence embeddings and structural features; evaluate discrimination between polyreactive and non-polyreactive VHHs on labeled benchmark datasets.

## Target and references

- labeled polyreactive/non-polyreactive VHH sequences from benchmark datasets
- structural features (SAP scores, exposed hydrophobic patches, charge distribution) where available
- declared train/test splits and evaluation metrics

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Compute polyreactivity prediction probabilities per sequence; report ROC-AUC, F1 and calibration metrics per model; compare sequence-only vs structure-augmented approaches; retain dataset version and model checkpoint provenance.

## Published and methodological sources

- **Source:** NbBench: Benchmarking Language Models for Comprehensive Nanobody Tasks, Mach. Learn.: Sci. Technol. 6, 040502 (2025)  
  Polyreactivity prediction as one of 8 benchmark tasks; stability and polyreactivity assessed using sequence-only and structure-aware language model embeddings; labeled datasets for polyreactive vs non-polyreactive nanobodies; binary classification with ROC-AUC and F1 metrics.
- **Source:** High-throughput developability assessment of 181 untagged VHH single-domain antibodies, PMC13772841 (2025)  
  181 diverse VHH panel with physicochemical characterization; statistical analyses connect physicochemical properties to sequence features; machine learning models for selected characterization endpoints; polyreactivity against multiple antigens as developability liability.
- **Method:** ESM-2, AbLang2, AntiBERTa2 language model embeddings + classifiers  
  Sequence embedding + MLP binary classifier; structure-aware features (SAP, hydrophobic patches) as auxiliary inputs; per-sample prediction probabilities and confidence intervals.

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
**Directory:** `results/task_007_nanobody_polyreactivity_prediction/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_007_nanobody_polyreactivity_prediction`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_007_nanobody_polyreactivity_prediction/reference.md)
- [Execution records](../../runs/task_007_nanobody_polyreactivity_prediction/)

# Task: task_007_proteinmpnn_cdr_inverse_folding_benchmark

**ProteinMPNN CDR inverse folding recovery benchmark on VHH panel**

## Description

Evaluate the ability of inverse folding models (ProteinMPNN, ESM-IF, AntiFold, LM-Design) to recover native CDR sequences in VHH antibodies using held-out SAbDab structures, and quantify the performance drop from Fab to VHH antibodies.

## Target and references

- held-out VHH test set from SAbDab (n=61) with native CDR sequences
- held-out Fab test set from SAbDab (n=203) for cross-format comparison
- declared CDR boundary definitions under IMGT or Chothia numbering

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Compute per-CDR sequence recovery and similarity for each model on VHH vs Fab; report format-specific performance gaps; retain sequence similarity metric definitions and amino acid recovery rates separately.

## Published and methodological sources

- **Source:** Benchmarking inverse folding models for antibody CDR sequence design, PLoS One 20(6): e0324566 (2025), https://doi.org/10.1371/journal.pone.0324566  
  Curated 61 VHH and 203 Fab structures from SAbDab (<3.5Å resolution, 95% sequence identity cutoff); ProteinMPNN and ESM-IF struggle with antibody-specific nuances; LM-Design demonstrates adaptability across VHH antibodies with highest recovery and similarity scores across all CDR regions; AntiFold superior for Fab but reduced efficacy for VHH due to training data bias; recovery rates measured by sequence similarity and amino acid recovery for CDRH1, CDRH2, CDRH3 separately.
- **Method:** ProteinMPNN, ESM-IF, AntiFold, LM-Design model lineage  
  Backbone-conditioned sequence design with declared sampling temperature and sequences-per-backbone budget; recovery rate and sequence similarity metrics per CDR region.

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
**Directory:** `results/task_007_proteinmpnn_cdr_inverse_folding_benchmark/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_007_proteinmpnn_cdr_inverse_folding_benchmark`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_007_proteinmpnn_cdr_inverse_folding_benchmark/reference.md)
- [Execution records](../../runs/task_007_proteinmpnn_cdr_inverse_folding_benchmark/)

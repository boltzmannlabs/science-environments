# Task: task_012_vhh_bench_cdr3_conformation_complex_prediction

**VHH-Bench: nanobody-antigen complex prediction across CDR3 conformations**

## Description

Evaluate nanobody-antigen complex prediction across CDR3 conformational categories (kinked vs extended; extended split into concave/convex/loop) using AF3, Boltz-2, Chai-1, ESMFold2, HF3 and Protenix-v2; report DockQ, ipTM, RMSD and per-category CDR3 metrics.

## Target and references

- 92 SAbDab nanobody-antigen complexes with declared CDR3 conformation categories
- declared predictor set (AF3, Boltz-2, Chai-1, ESMFold2, HF3, Protenix-v2) with seed protocol
- ANARCI numbering and CDR boundary definitions

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Classify each complex into CDR3 conformation categories; run predictions per declared method; compute DockQ/ipTM/RMSD and CDR3 metrics per category; report per-category performance gaps; retain dataset snapshot and predictor versions.

## Published and methodological sources

- **Source:** VHH-Bench: A Benchmarking Framework for Evaluating Nanobody-Antigen Complex Predictions Across CDR3 Conformations, 2026, https://github.com/haiboyugroup/VHH-Bench (ResearchGate 416598590)  
  Benchmark dataset of 92 nanobody-antigen complexes from SAbDab classified into CDR3 conformational categories: kinked (N=57) and extended (N=24), with extended further split into concave/convex/loop; kinked nanobodies possess longer CDR3 loops than extended (means ~15 vs ~11 residues); six deep-learning predictors evaluated (AlphaFold3, Boltz-2, Chai-1, ESMFold2, HF3, Protenix-v2); error increases with CDR3 length consistent with greater conformational flexibility of longer loops; CDR3 length not a major determinant of docking accuracy; evaluation metrics include DockQ, ipTM, RMSD and CDR3-specific analysis.
- **Method:** ANARCI-based CDR3 conformation classification + structure prediction + evaluation pipeline  
  Structures classified as kinked/extended then concave/convex/loop; per-category prediction with single random seed per complex; evaluation organized by prediction method and structural category.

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
**Directory:** `results/task_012_vhh_bench_cdr3_conformation_complex_prediction/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_012_vhh_bench_cdr3_conformation_complex_prediction`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_012_vhh_bench_cdr3_conformation_complex_prediction/reference.md)
- [Execution records](../../runs/task_012_vhh_bench_cdr3_conformation_complex_prediction/)

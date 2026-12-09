# Task: task_005_multi_interface_format_comparison

**Same target pair across multiple nanobody formats (joint multi-interface design)**

## Description

For one declared target pair, generate designs in tandem-VHH and at least one alternative compact format. Compare hotspot coverage, CDR interaction compliance, geometry validity and interface energies across formats to test whether joint multi-interface generation avoids the incompatibilities produced by independent design and post-hoc assembly.

## Target and references

- **Pinned Targets & Complexes:** Human EGFR (7D12 VHH, [PDB 4KRL](https://www.rcsb.org/structure/4KRL)) × Human HER2 (2Rs15d VHH, [PDB 5MY6](https://www.rcsb.org/structure/5MY6))
- declared target pair with both epitope maps
- at least two declared formats with geometry constraints
- reference binders or reference complex energies per arm

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Generate per-format candidate sets under identical budgets; report the four pass rates per format; keep format-specific metric definitions distinguishable in comparisons.

## Published and methodological sources

- **Source:** OFAntibody, arXiv 2610.09548  
  Four evaluation metrics: Hotspot Pass Rate (both interfaces satisfy hotspot constraints; per-interface coverage >60%; min Ca-to-arm-atom distance <9 A), CDR Interaction Pass Rate (format-specific CDR-antigen distance criteria, all arms simultaneously), Geometry Pass Rate (hotspot + CDR criteria without severe clashes), Energy Pass Rate (both arms <= reference Rosetta interface energy); reported hotspot pass 94-100%, average hotspot coverage 96.79%, CDR interaction 69%/10%/68% and energy 60%/13%/8% across EGFRx CD3 (diabody, PDB 9IP8), CD28x CD3 (CODV-like, PDB 6O8D) and EGFR 7D12xEgA1 (tandem VHH)
- **Method:** RFantibody and BoltzGen nanobody generation lineage  
  Structure-conditioned nanobody generation with declared scaffolds and editable positions; multichain inputs require explicit head assignment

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
**Directory:** `results/task_005_multi_interface_format_comparison/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_005_multi_interface_format_comparison`
- Environment: `nanobody_bispecific_design`
- [Benchmark reference](../../benchmark/definitions/task_005_multi_interface_format_comparison/reference.md)
- [Execution records](../../runs/task_005_multi_interface_format_comparison/)

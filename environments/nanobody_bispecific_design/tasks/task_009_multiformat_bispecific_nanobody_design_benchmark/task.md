# Task: task_009_multiformat_bispecific_nanobody_design_benchmark

**Multi-format bispecific nanobody design benchmark (tandem VHH, diabody, CODV)**

## Description

Evaluate format-conditioned de novo bispecific design across tandem VHH, diabody and CODV formats with arm-aware multi-hotspot routing; report hotspot pass rates and energy pass rates per format against published reference values.

## Target and references

- **Pinned Targets & Complexes:** Human PD-L1 (KN035 VHH, [PDB 5JDS](https://www.rcsb.org/structure/5JDS)) × Human VEGF-A (anti-VEGF VHH / [PDB 1BJ1](https://www.rcsb.org/structure/1BJ1)) across tandem VHH, diabody and CODV formats
- declared dual-target antigen pairs with per-target hotspot definitions
- declared format set (tandem VHH, diabody, CODV) with linker/geometry constraints
- ternary complex structural references for supervision

**Antibody format:** Tandem VHH / bispecific nanobody constructs
**Objective:** Generate per-format bispecific designs; verify hotspot satisfaction per arm; compute energy pass rates per format; report per-task tables; retain format-conditioned generation settings and reference values separately.

## Published and methodological sources

- **Source:** De novo design of monoclonal and bispecific antibodies with OFAntibody, arXiv 2610.09548 (2026), https://arxiv.org/abs/2610.09548  
  All-atom generative framework for de novo monoclonal and bispecific antibody design; arm-aware multi-hotspot routing allows independent specification of hotspot sets for different targets with explicit assignment of each hotspot set to its corresponding antibody binding arm; structural dataset of experimentally resolved ternary complexes with three interacting molecular components; bispecific formats: tandem VHH, diabody and CODV; reference values: hotspot pass rates 94-100% across three evaluated tasks; energy pass rates 60% (diabody), 13% (tandem VHH) and 8% (CODV).
- **Method:** Arm-aware multi-hotspot routing + ternary-complex structural supervision + format-conditioned generation  
  Per-format hotspot satisfaction and energy pass-rate accounting; per-task evaluation tables.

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
**Directory:** `results/task_009_multiformat_bispecific_nanobody_design_benchmark/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_009_multiformat_bispecific_nanobody_design_benchmark`
- Environment: `nanobody_bispecific_design`
- [Benchmark reference](../../benchmark/definitions/task_009_multiformat_bispecific_nanobody_design_benchmark/reference.md)
- [Execution records](../../runs/task_009_multiformat_bispecific_nanobody_design_benchmark/)

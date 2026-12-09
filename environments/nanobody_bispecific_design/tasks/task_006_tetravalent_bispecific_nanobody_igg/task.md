# Task: task_006_tetravalent_bispecific_nanobody_igg

**Tetravalent bispecific nanobody-based IgG design for biparatopic engagement**

## Description

Design tetravalent bispecific nanobody immunoglobulins (bsNb4-Ig) by replacing VH/VL domains of a conventional antibody with two different nanobodies targeting distinct epitopes; evaluate on-yeast epitope binning accuracy and tetramer assembly geometry.

## Target and references

- SARS-CoV-2 RBD structure with declared distinct epitope sites
- engineered human VH3-23 framework nanobody sequences
- conventional IgG antibody template (heavy and light chains)
- declared Gly/Ser linker sequences and domain swap positions

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Assemble bsNb4-Ig constructs in silico; verify domain swap correctness and linker geometry; evaluate epitope binning consistency and tetramer assembly compatibility; retain experimental binding data separately from computational predictions.

## Published and methodological sources

- **Source:** Fully synthetic platform to rapidly generate tetravalent bispecific nanobody-based immunoglobulins, PNAS 120(9): e2216612120 (2023), https://doi.org/10.1073/pnas.2216612120  
  Fully synthetic nanobody library based on engineered human VH3-23 variable gene; multispecific antibody-like format for biparatopic target engagement; on-yeast epitope binning strategy to rapidly map nanobody specificities; tetravalent bsNb4-Ig formed by replacing VH and VL domains with two nanobodies targeting distinct SARS-CoV-2 RBD epitopes; flexible Gly/Ser linker ensuring 2:2 ratio; simultaneous nanobody engagement on single RBD, multiple RBDs with spike trimer, or interspike cross-linking; intended mode of interaction confirmed by structures.
- **Method:** Yeast surface display + on-yeast epitope binning + structural validation  
  Nanobody selection against antigen via yeast display; epitope binning via competition assays; structural confirmation of intended tetrameric assembly; binding affinity and avidity assessment.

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
**Directory:** `results/task_006_tetravalent_bispecific_nanobody_igg/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_006_tetravalent_bispecific_nanobody_igg`
- Environment: `nanobody_bispecific_design`
- [Benchmark reference](../../benchmark/definitions/task_006_tetravalent_bispecific_nanobody_igg/reference.md)
- [Execution records](../../runs/task_006_tetravalent_bispecific_nanobody_igg/)

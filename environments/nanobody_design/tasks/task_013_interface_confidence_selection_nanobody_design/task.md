# Task: task_013_interface_confidence_selection_nanobody_design

**Interface confidence as a selection criterion for computational nanobody design**

## Description

Test whether predicted interface confidence (ipTM) actually selects designs that engage the target epitope in computational nanobody design; quantify the confidence-epitope-engagement association and test multi-seed replication as a discriminator.

## Target and references

- survivin BIR-domain groove target structure with declared epitope residues
- declared nanobody loop design generation protocol
- declared co-folding method and seed budget for replication

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Design and co-fold candidate nanobody loops; verify epitope contact per predicted complex; compute confidence-engagement association statistics with confidence intervals; run declared multi-seed replication on tied candidates; report in-silico-only scope explicitly.

## Published and methodological sources

- **Source:** Benchmarking interface confidence as a selection criterion for computational nanobody design against survivin's BIR-domain groove, bioRxiv 2026.10.04.753929 (2026), https://doi.org/10.1101/2026.10.04.753929  
  200 nanobody loops designed against the survivin BIR-domain groove, 196 co-folded, epitope contact checked in every predicted complex; confidence showed no detectable association with epitope engagement (rho = +0.100, 95% CI -0.04 to +0.24, n=196); highest and lowest confidence quartiles failed alike (odds ratio 0.97, 95% CI 0.41 to 2.26); confidence tracked the run's other confidence estimates (rho = +0.61); twelve-seed replication separated two candidates the criteria had not: one reached the complete epitope in 10 of 12 runs, the other never; across 155 predictions the top-ranked model was no better than one drawn at random from its five (P = 0.610); only 3 of 31 candidates failed on every model; nothing was assayed - in silico candidate only.
- **Method:** Nanobody loop design + co-folding + epitope-contact verification + multi-seed replication  
  Per-candidate epitope-contact verification in predicted complexes; confidence-vs-engagement association statistics; per-seed replication scoring.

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
**Directory:** `results/task_013_interface_confidence_selection_nanobody_design/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_013_interface_confidence_selection_nanobody_design`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_013_interface_confidence_selection_nanobody_design/reference.md)
- [Execution records](../../runs/task_013_interface_confidence_selection_nanobody_design/)

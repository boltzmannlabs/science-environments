# Task: task_008_nanobody_epitope_binning_by_clustering

**Nanobody epitope binning using sequence, structural and ML similarity measures**

## Description

Cluster nanobodies by epitope using sequence similarity, structural similarity and machine learning embeddings; evaluate multiple-occupancy-consistent-cluster-members-fraction (MOCM) for epitope binning accuracy on public datasets.

## Target and references

- public antibody/nanobody datasets with known epitope labels (PTx, OVA, or similar)
- sequence and structure inputs for clustering methods
- declared MOCM evaluation protocol and threshold ranges

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Compute clustering assignments per method; evaluate MOCM fraction for each method/parametrization; report per-dataset performance gaps; retain clustering method versions and dataset revisions.

## Published and methodological sources

- **Source:** Benchmarking antibody clustering methods using sequence, structural, and machine learning similarity measures for antibody discovery applications, Front. Mol. Biosci. 11: 1352508 (2024), https://doi.org/10.3389/fmolb.2024.1352508  
  Epitope binning metrics: desirable property is placing antibodies against single epitope in single cluster; MOCM (multiple occupancy consistent clusters members fraction) introduced by Spoendlin et al. 2023; clonotype and paratope clustering outperform embeddings in second place; structural clustering achieved mediocre performance; PTx and OVA dataset parametrizations achieved radically different results showing data-dependency challenge; web app at clap.naturalantibody.com for exploring similarity across sequence, embedding, structural, paratope dimensions.
- **Method:** Sequence alignment, structural alignment (TM-align), language model embeddings, paratope distance clustering  
  Per-method clustering with threshold optimization; MOCM fraction as evaluation metric; per-dataset parametrization sensitivity analysis.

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
**Directory:** `results/task_008_nanobody_epitope_binning_by_clustering/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_008_nanobody_epitope_binning_by_clustering`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_008_nanobody_epitope_binning_by_clustering/reference.md)
- [Execution records](../../runs/task_008_nanobody_epitope_binning_by_clustering/)

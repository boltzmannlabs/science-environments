# Task: task_017_generative_cdr3_nanobody_design_epitope_landscape

**Deep generative CDR3 nanobody design with epitope landscape profiling**

## Description

Design nanobody CDR3 sequences with a deep generative model (AiCDR-style with dual external guiders) for declared epitopes; profile binding hotspots by docking and evaluate naturalness/diversity of generated CDR3 repertoires.

## Target and references

- **Pinned 6-Target Panel:** Human PD-L1 ([PDB 5JDS](https://www.rcsb.org/structure/5JDS)), EGFR ([PDB 4KRL](https://www.rcsb.org/structure/4KRL)), HER2 ([PDB 5MY6](https://www.rcsb.org/structure/5MY6)), SARS-CoV-2 RBD ([PDB 6WAQ](https://www.rcsb.org/structure/6WAQ)), Influenza HA ([PDB 6FYU](https://www.rcsb.org/structure/6FYU)), and Hen Egg-White Lysozyme ([PDB 1MEL](https://www.rcsb.org/structure/1MEL))
- declared target antigen structures and epitope definitions (six-target or subset)
- declared generative model (AiCDR or equivalent) with guider configuration
- docking and scoring protocol declarations

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Generate CDR3 repertoires per target; compute naturalness/diversity metrics; dock and profile hotspots per target; report which designs concentrate on functional epitopes; retain generation settings and model versions.

## Published and methodological sources

- **Source:** Computational nanobody design through deep generative modeling and epitope landscape profiling, Comput Struct Biotechnol J (2025), https://doi.org/10.1016/j.csbj.2025.07.052  
  AiCDR model with dual external guiders enhancing sequence naturalness and diversity in CDR3 generation; approximately 10,000 CDR3 sequences generated; structure-based docking revealed nanobody binding hotspots enriched in functional epitopes across six representative targets; two nanobodies predicted to target Omicron RBD experimentally validated to neutralize SARS-CoV-2 in vitro.
- **Method:** Deep generative CDR3 modeling + structure-based docking + hotspot profiling  
  Per-target hotspot maps from docking; CDR3 repertoire naturalness and diversity metrics; experimental-validation cross-checks where available.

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
**Directory:** `results/task_017_generative_cdr3_nanobody_design_epitope_landscape/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_017_generative_cdr3_nanobody_design_epitope_landscape`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_017_generative_cdr3_nanobody_design_epitope_landscape/reference.md)
- [Execution records](../../runs/task_017_generative_cdr3_nanobody_design_epitope_landscape/)

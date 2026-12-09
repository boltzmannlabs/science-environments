# Task: task_006_nanobody_binding_ranking_panel

**Nanobody binding-affinity ranking on a released panel**

## Description

Rank VHH variants from a released single-domain antibody binding dataset against their antigen using frozen computational scores. Report correlation against source labels with the source coverage rules, a deterministic shortlist, and explicit handling of failed or missing scores. Analog of monoclonal tasks 019-023 restricted to VHH panels.

## Target and references

- **Dataset:** ANDD (Antibody and Nanobody Design Dataset), Zenodo 18151718, frozen revision with nanobody subset (6,477 sequences with structure, 4,385 with antigen binding pairs); row manifest with source parent, antigen, candidate IDs, and binding affinity labels (KD, IC50, or qualitative)
- **Panel structure:** Each row represents one VHH variant scored against its declared antigen; dataset revision and row manifest frozen before task execution
- **Structure template mapping:** PDB structure IDs for structure-conditioned scores; template availability flags per row
- **Source dataset:** ANDD (Sci Data 2026, doi:10.1038/s41597-026-06878-0); nanobody subset extracted from PLAbDab, SAbDab, and OAS integrated compilation

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Score the existing variants without editing sequences; freeze score definitions and direction before joining labels; report downloaded versus successfully scored counts separately.

## Published and methodological sources

- **Source:** A Unified Dataset for Antibody and Nanobody Design Including Sequence, Structure, and Binding Affinity Data (ANDD), Sci Data (2026), https://doi.org/10.1038/s41597-026-06878-0; released data https://doi.org/10.5281/zenodo.18151718  
  Largest compiled antibody/nanobody binding dataset: 48,683 sequences, 24,941 structures, 12,575 antigen sequences, 9,557 binding pairs; nanobody subset 6,477 with structure and 4,385 with antigen; ANTIPASTI-augmented values for 2,271 pairs must stay labeled as predicted, not measured
- **Method precedent:** AbBiBench, arXiv 2506.04235; AB-Bind, PMC4815335  
  Ranking endpoint methodology: frozen scores before label join, Spearman correlation over a documented common population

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
**Directory:** `results/task_006_nanobody_binding_ranking_panel/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_006_nanobody_binding_ranking_panel`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_006_nanobody_binding_ranking_panel/reference.md)
- [Execution records](../../runs/task_006_nanobody_binding_ranking_panel/)

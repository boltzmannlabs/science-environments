# Task: task_005_epitope_conditioned_cdrh3_grafting

**Epitope-conditioned CDRH3 grafting into a fixed humanized framework**

## Description

Graft or generate CDRH3 sequences conditioned on a mapped epitope into one declared humanized VHH framework, preserving framework sequence, flanking CDR1/CDR2 and internal geometry. Assess interface geometry, humanness and surface-property liabilities, then rank candidates under a predeclared rule with matched random-CDR and therapeutic-CDR controls.

## Target and references

- **Pinned Target & Complex:** Human HER2 Domain I — Anti-HER2 2Rs15d CDRH3 ([PDB 5MY6](https://www.rcsb.org/structure/5MY6)) grafted onto humanized NbBCII10 framework ([PDB 3EAK](https://www.rcsb.org/structure/3EAK))
- declared humanized VHH framework with CDR boundaries
- mapped target epitope with residue identities
- random-CDR and therapeutic-CDR control panels

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Change CDRH3 only; keep framework and flanking CDRs protected; report humanness against both control panels with explicit denominators.

## Published and methodological sources

- **Source:** Vincke et al., A General Strategy to Humanize a Camelid Single-domain Antibody and Identification of a Universal Humanized Nanobody Scaffold, J Biol Chem 284, 3273-3284 (2009), https://doi.org/10.1074/jbc.M806889200  
  Humanization framework strategy and universal humanized scaffold definition
- **Source:** Nakakido et al., Development of novel humanized VHH synthetic libraries based on physicochemical analyses, Sci Rep (2024), https://doi.org/10.1038/s41598-024-70513-4  
  Physicochemically designed humanized VHH library criteria
- **Source:** De novo design of epitope-specific antibodies via a structure-driven computational workflow, Nat Commun 17 (2026), https://doi.org/10.1038/s41467-025-67361-9  
  Structure-driven epitope-specific workflow precedent with published evaluation figures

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
**Directory:** `results/task_005_epitope_conditioned_cdrh3_grafting/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_005_epitope_conditioned_cdrh3_grafting`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_005_epitope_conditioned_cdrh3_grafting/reference.md)
- [Execution records](../../runs/task_005_epitope_conditioned_cdrh3_grafting/)

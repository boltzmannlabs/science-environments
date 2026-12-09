# Task: task_004_vhh_humanization_immunogenicity_screening

**VHH humanization with humanness and immunogenicity-risk screening**

## Description

Humanize lead camelid VHHs onto a declared humanized framework while retaining binding regions. Score humanness with human-repertoire prevalence methods, flag residual immunogenicity liabilities, and compare against therapeutic-CDR and random-CDR controls in the same framework.

## Target and references

- **Pinned Target & Lead Camelid VHHs:** Anti-HER2 2Rs15d ([PDB 5MY6](https://www.rcsb.org/structure/5MY6)) & Anti-EGFR 7D12 ([PDB 4KRL](https://www.rcsb.org/structure/4KRL)) humanized onto human IGHV3-23 framework
- declared lead camelid VHH with binding regions
- declared humanized framework
- therapeutic-CDR and random-CDR control panels
- human immunoglobulin repertoire reference snapshot

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Produce humanized candidates with explicit protected-position records; report humanness against both control panels with denominators; state that humanness scores alone do not establish reduced immunogenicity.

## Published and methodological sources

- **Source:** Vincke et al., J Biol Chem 284, 3273-3284 (2009), https://doi.org/10.1074/jbc.M806889200  
  General strategy to humanize a camelid single-domain antibody and the universal humanized nanobody scaffold
- **Source:** Atomically accurate de novo design of antibodies with RFdiffusion, Nature 649 (2026), Methods 6.7 and Supplementary Fig. 1d  
  OASis Identity humanness with relaxed peptide prevalence >=10% of subjects; analysis uses 100 designs per campaign and 400 therapeutic-CDR controls in the same humanized framework; designed VHHs more human-like than random-CDR controls and less human-like than therapeutic-CDR controls
- **Source:** Nakakido et al., Sci Rep (2024), https://doi.org/10.1038/s41598-024-70513-4  
  Physicochemical-analysis-based humanized VHH synthetic library design; camelid VHH framework similarity to human VH reduces immunogenicity potential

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
**Directory:** `results/task_004_vhh_humanization_immunogenicity_screening/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_004_vhh_humanization_immunogenicity_screening`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_004_vhh_humanization_immunogenicity_screening/reference.md)
- [Execution records](../../runs/task_004_vhh_humanization_immunogenicity_screening/)

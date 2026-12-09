# Task: task_004_reference_vhh_affinity_maturation

**Reference VHH affinity maturation with matched controls**

## Description

Take a verified therapeutic camelid VHH-antigen complex, propose paratope and CDR mutations under a declared edit mask, and score candidates with interface-energy and stability methods. Compare every candidate against the frozen native reference under matched partner selections, scoring protocol and structure preparation.

## Target and references

- **Pinned Target & Complex:** SARS-CoV-2 Spike RBD — VHH72 ([PDB 6WAQ](https://www.rcsb.org/structure/6WAQ)) reference VHH affinity maturation
- declared therapeutic VHH-antigen complex with verified chain mapping
- declared edit mask (permitted CDR/paratope positions)
- frozen native reference structure and sequence

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Propose mutations only inside the declared mask; report every candidate against the matched native reference; keep predicted and measured quantities separately labeled.

## Published and methodological sources

- **Source:** Ab-SELDON, J Chem Inf Model (2026), https://doi.org/10.1021/acs.jcim.5c01924; released optimization data https://doi.org/10.5281/zenodo.15803983  
  Released VHH optimization data with measured outcomes; used here as source-identity reference, not as a precomputed candidate table
- **Source:** Design of nanobody-based bispecific constructs by in silico affinity maturation and umbrella sampling simulations, Comput Struct Biotechnol J (2023), https://doi.org/10.1016/j.csbj.2022.12.021  
  Documented maturation precedents E50M/T53F and Y31W/Y108W; PDB 5M2J and 4GRW complexes
- **Method:** AB-Bind / PRODIGY-style interface ddG and affinity estimation, https://pmc.ncbi.nlm.nih.gov/articles/PMC4815335/  
  Interface-energy endpoints must retain units, score function and partner selections; PRODIGY Kd estimates are separate from measured values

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
**Directory:** `results/task_004_reference_vhh_affinity_maturation/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_004_reference_vhh_affinity_maturation`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_004_reference_vhh_affinity_maturation/reference.md)
- [Execution records](../../runs/task_004_reference_vhh_affinity_maturation/)

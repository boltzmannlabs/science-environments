# Task: task_007_noncanonical_amino_acid_bispecific_nanobody

**Noncanonical amino acid-aided bispecific nanobody design with oxime ligation**

## Description

Design bispecific nanobodies using genetically encoded noncanonical amino acids (pAcF) for site-specific conjugation; compare thermostability and binding affinity of ncAA-bridged BsNb versus simple fusion protein.

## Target and references

- PV2 and PV3 anti-PD-L1 nanobody sequences and crystal structures
- PD-L1 antigen structure
- declared pAcF incorporation sites (S71 in PV2, N77 in PV3)
- aminooxy-functionalized TET/BCN linker sequences

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Identify pAcF sites computationally; simulate conjugation geometry and heterodimer assembly; predict thermostability and binding affinity improvements; report conjugation efficiency and structural compatibility separately from published experimental values.

## Published and methodological sources

- **Source:** Noncanonical amino acid-aided synthesis of anti-PD-L1 bispecific nanobody for colon cancer immunotherapy, Commun Biol 8, 922 (2025), https://doi.org/10.1038/s42003-025-09222-1  
  Bispecific nanobody (BsNb-PD-L1) against PD-L1 using ncAA p-acetylphenylalanine (pAcF); computational protocol to identify pAcF incorporation sites; PV2 and PV3 nanobodies (86.5% sequence identity) conjugated via aminooxy-functionalized linkers and copper-free Huisgen cycloaddition; PV2-S71 + PV3-N77 exhibited 74.9% conjugation yield; measured Tm 56.8°C for ncAA BsNb vs 50.5°C for fusion protein; apparent binding affinity EC50 6.1 nM for BsNb-ncAA vs 61.1 nM for fusion (10-fold improvement); SPR kD 6.34 nM for BsNb-ncAA vs 63.5 nM for fusion; improved CD8+ T cell infiltration and tumor growth inhibition in vivo.
- **Method:** Molecular docking + ncAA site identification + oxime ligation + cycloaddition conjugation  
  Computational docking to identify pAcF incorporation sites; selective coupling via aminooxy-alkoxyamine linkers; copper-free [3+2] Huisgen cycloaddition for heterodimeric bispecific assembly; SDS-PAGE and SEC for conjugation verification.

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
**Directory:** `results/task_007_noncanonical_amino_acid_bispecific_nanobody/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_007_noncanonical_amino_acid_bispecific_nanobody`
- Environment: `nanobody_bispecific_design`
- [Benchmark reference](../../benchmark/definitions/task_007_noncanonical_amino_acid_bispecific_nanobody/reference.md)
- [Execution records](../../runs/task_007_noncanonical_amino_acid_bispecific_nanobody/)

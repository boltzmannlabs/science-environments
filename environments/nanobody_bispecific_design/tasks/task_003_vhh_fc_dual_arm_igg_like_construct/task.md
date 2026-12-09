# Task: task_003_vhh_fc_dual_arm_igg_like_construct

**VHH-Fc dual-arm IgG-like bispecific construct design**

## Description

Assemble tandem-VHH-on-Fc constructs in monovalent, bivalent and tandem formats for a declared two-epitope target pair. Evaluate chain connectivity, domain organization, steric accessibility of both arms and interface compatibility of the fused architecture against matched format controls.

## Target and references

- **Pinned Targets & Complexes:** Human PD-L1 (Envafolimab / KN035 VHH, [PDB 5JDS](https://www.rcsb.org/structure/5JDS)) × Human CTLA-4 (KN046 lineage) on human IgG1 Fc ([PDB 1L6X](https://www.rcsb.org/structure/1L6X))
- declared two-epitope target pair with reference binders
- human IgG1 Fc template structure
- declared format variants (monovalent, bivalent, tandem-on-Fc)
- inter-domain linker definition

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Verify construct connectivity and domain order; assess both arms' accessibility and mutual steric compatibility; compare formats under matched evaluation conditions.

## Published and methodological sources

- **Source:** Engineering tandem VHHs to target different epitopes to enhance ADCC, PMC13145349  
  Tandem 7D12-EGA1 engineered onto human IgG1 Fc in monovalent, bivalent and tandem formats; tandem format mediated significantly stronger ADCC without significant changes in cell binding; Fc template PDB 1HZH; GGGGSGGGGS inter-domain linker
- **Source:** OFAntibody, arXiv 2610.09548  
  Multi-format evaluation framework (tandem VHH, diabody, CODV-like) with format-specific CDR-antigen distance criteria; joint multi-interface generation reduces geometric incompatibilities from independent design and post-hoc assembly
- **Source:** Zhai et al., Generation of a safe and efficacious llama single-domain antibody fragment (VHH) targeting the membrane-proximal region of 4-1BB, J ImmunoTher Cancer 9 (2021)  
  Llama VHH 4-1BB bispecific engineering precedent for cancer therapeutic formats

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
**Directory:** `results/task_003_vhh_fc_dual_arm_igg_like_construct/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_003_vhh_fc_dual_arm_igg_like_construct`
- Environment: `nanobody_bispecific_design`
- [Benchmark reference](../../benchmark/definitions/task_003_vhh_fc_dual_arm_igg_like_construct/reference.md)
- [Execution records](../../runs/task_003_vhh_fc_dual_arm_igg_like_construct/)

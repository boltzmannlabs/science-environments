# Task: task_003_cdr3_conformation_classification

**CDR3 conformation (compact versus extended) classification and developability linkage**

## Description

Classify candidate CDR3 conformations into compact and extended subtypes, relate conformation class to developability descriptors, and test whether conformation-aware descriptors outperform total CDR3 length for developability discrimination on the declared panel.

## Target and references

- **Pinned Structural Panel (Extended vs. Bent/Kinked CDR3):** cAb-Lys3 (extended, [PDB 1MEL](https://www.rcsb.org/structure/1MEL)), 7D12 (kinked, [PDB 4KRL](https://www.rcsb.org/structure/4KRL)), VHH72 ([PDB 6WAQ](https://www.rcsb.org/structure/6WAQ)), and 2Rs15d ([PDB 5MY6](https://www.rcsb.org/structure/5MY6))
- declared VHH candidate panel with structures or reliable models
- CDR3 boundary definition under a declared numbering scheme
- developability descriptor panel with parameter settings

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Assign conformation classes with a declared rule; compare conformation-aware versus length-only discrimination; retain descriptor parameter sensitivity as part of the reported scope.

## Published and methodological sources

- **Source:** Therapeutic Nanobody Profiler / Gordon et al., Commun Biol (2026) and PMC13628136 review  
  Experimental mapping showed both extended and compact CDR3 subtypes can be developable, suggesting conformation-aware descriptors are more informative than total CDR length alone
- **Source:** High-throughput developability assessment of 181 untagged VHH single-domain antibodies, PMC13772841 (2025)  
  Statistical connection of physicochemical properties to sequence features with machine-learning predictive models for selected endpoints
- **Source:** Molecular surface descriptors to predict antibody developability: sensitivity to parameters, structure models, and conformational sampling, PMC11168226 (2024)  
  SAP, HPATCH and CDR.PSH descriptor sensitivity analysis; extreme negative Fv charge linked to high-concentration viscosity, extreme positive charge to fast clearance and polyspecificity; large hydrophobic patches to aggregation, poor solubility and filtration efficiency; six proposed developability risk flags outperforming TAP rules on case studies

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
**Directory:** `results/task_003_cdr3_conformation_classification/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_003_cdr3_conformation_classification`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_003_cdr3_conformation_classification/reference.md)
- [Execution records](../../runs/task_003_cdr3_conformation_classification/)

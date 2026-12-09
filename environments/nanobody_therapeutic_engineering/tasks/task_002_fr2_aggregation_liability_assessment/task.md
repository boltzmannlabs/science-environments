# Task: task_002_fr2_aggregation_liability_assessment

**FR2-region aggregation-liability assessment and ranking**

## Description

Assess aggregation propensity of candidate VHHs with structure-aware and FR2-specific methods, flag exposed-FR2-tetrad liabilities, and rank candidates for developability risk against matched native controls. Keep general-purpose aggregation predictions separately identified from FR2-specific ones.

## Target and references

- **Pinned VHH Reference Panel:** cAb-Lys3 ([PDB 1MEL](https://www.rcsb.org/structure/1MEL)), humanized NbBCII10 ([PDB 3EAK](https://www.rcsb.org/structure/3EAK)), anti-EGFR 7D12 ([PDB 4KRL](https://www.rcsb.org/structure/4KRL)), and anti-HER2 2Rs15d ([PDB 5MY6](https://www.rcsb.org/structure/5MY6))
- declared VHH candidate panel
- native VHH control panel with measured or reference aggregation behavior
- FR2 residue definition under a declared numbering scheme

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Report both general and FR2-specific aggregation assessments per candidate with their distinct definitions; rank candidates under a predeclared risk rule; keep score scales distinguishable.

## Published and methodological sources

- **Source:** Computational Prediction of Single-Domain Immunoglobulin Aggregation Propensities Facilitates Discovery and Humanization of Recombinant Nanobodies, PMC12452744 (2025)  
  Hypothesizes and develops the conserved FR2 region of VHH domains as a primary determinant of nanobody aggregation potential; sequence-based method based on FR2 characteristics; positions itself as complementary to general tools such as AGGRESCAN3D 2.0, which do not explicitly consider the FR2 contribution
- **Source:** Therapeutic Nanobody Profiler, Commun Biol (2026)  
  Exposed framework-2 tetrad as a nanobody developability liability; CDR3 compactness and tetrad motif identity combined with surface patch analyses
- **Method:** AGGRESCAN3D 2.0, SAP, CamSol, Aggscore method lineage  
  General protein aggregation predictors; must retain their own score definitions and not be merged with FR2-specific scores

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
**Directory:** `results/task_002_fr2_aggregation_liability_assessment/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_002_fr2_aggregation_liability_assessment`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_002_fr2_aggregation_liability_assessment/reference.md)
- [Execution records](../../runs/task_002_fr2_aggregation_liability_assessment/)

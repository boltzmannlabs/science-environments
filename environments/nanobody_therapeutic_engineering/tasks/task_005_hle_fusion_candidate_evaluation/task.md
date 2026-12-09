# Task: task_005_hle_fusion_candidate_evaluation

**Half-life-extension fusion candidate evaluation (in silico)**

## Description

Evaluate anti-albumin VHH fusion candidates for half-life extension: verify albumin epitope engagement, assess fusion geometry and linker variants, and rank candidates by predicted exposure-relevant properties. Published in vivo pharmacokinetic values are retained as separate provenance and are never presented as computed results.

## Target and references

- **Pinned Targets & Fusion Constructs:** Anti-TNF-α VHH (Ozoralizumab) / Anti-IL-17A/F VHH (Sonelokimab) fused to Anti-HSA VHH ([PDB 5VNW](https://www.rcsb.org/structure/5VNW))
- declared target-binding VHH
- anti-albumin VHH reference with mapped epitope
- human serum albumin structure
- declared linker variants and fusion topologies

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Verify albumin engagement and retained target binding in silico; rank candidates on declared exposure-relevant properties; label all published PK values as external references with their source scope.

## Published and methodological sources

- **Source:** Kraft et al., iScience (2021), https://doi.org/10.1016/j.isci.2021.103044  
  NbHSA epitope mapping by hybrid structural approaches, tetrameric HSA-Nb complex, 771-fold half-life prolongation, endosomal-pH affinity correlation, Duraleukin fusion constructs
- **Source:** Toxins (2012), https://doi.org/10.3390/toxins4030141  
  376-fold clearance decrease and 4.9 d terminal half-life for anti-albumin-linked nanobodies across species and formats; renal elimination dominance for non-extended monomeric nanobodies
- **Source:** Pharmaceuticals (2026), https://doi.org/10.3390/ph19010120  
  Affinity threshold near KD < ~100 nM for maximal exposure; bivalency reduces exposure and increases kidney uptake at low albumin affinity
- **Source:** MedComm (2024), https://doi.org/10.1002/mco2.557  
  (G4S)3 versus (G4S)4 linker yield and binding comparison; s224c conjugation-site mutation effects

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
**Directory:** `results/task_005_hle_fusion_candidate_evaluation/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_005_hle_fusion_candidate_evaluation`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_005_hle_fusion_candidate_evaluation/reference.md)
- [Execution records](../../runs/task_005_hle_fusion_candidate_evaluation/)

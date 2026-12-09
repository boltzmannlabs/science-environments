# Task: task_001_tandem_vhh_domain_order_linker_design

**Tandem VHH domain order and linker design for a two-target construct**

## Description

Build tandem VHH constructs (VHH-linker-VHH) for two declared targets, compare N/C-terminal domain orders and flexible (GGGGS)n versus rigid (EAAAK)n linkers, and evaluate each architecture with dual-target interface energies and umbrella-sampling-derived PMF references where available.

## Target and references

- **Pinned Targets & Complexes:** Human TNF-α (VHH2, [PDB 5M2J](https://www.rcsb.org/structure/5M2J)) × Human IL-23 (37D5, [PDB 4GRW](https://www.rcsb.org/structure/4GRW))
- two declared target-antigen structures with verified chain mapping
- two declared reference VHH binders with complexes
- declared linker library (flexible and rigid, multiple lengths)
- domain-order variants (N-term/C-term assignments)

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Compare domain orders and linkers with matched dual-target interface energies; retain PMF/umbrella-sampling references separately from newly computed values; declare architecture-only versus redesigned-arm branches explicitly.

## Published and methodological sources

- **Source:** Design of nanobody-based bispecific constructs by in silico affinity maturation and umbrella sampling simulations, Comput Struct Biotechnol J (2023), https://doi.org/10.1016/j.csbj.2022.12.021  
  Seven architectures Bsn1-Bsn7 comparing domain order and (GGGGS)2/3/5 and (EAAAK)2/3/5 linkers; PDB 5M2J (VHH2-TNFa) and 4GRW (37D5-IL23); ColabFold/AlphaFold2 modeling, Verify3D/ERRAT/Ramachandran checks, GROMACS 20 ns equilibration, HADDOCK docking, WHAM PMF; dG_bind values: Bsn3-1 to IL-23 -15, to TNF-a -35 kcal/mol; flexible intermediate-length linker favored over rigid
- **Source:** Structure-Guided Stapling of Dimeric Conformations and Linker Engineering Enhance Thermostability and Fine-Tune Activity of Bispecific VHH Cytokine Agonists, Pharmaceuticals (2026), https://doi.org/10.3390/ph19010120  
  Linker shorter than 4 residues distorts receptor dimerization; extension beyond 10 residues progressively hinders activity
- **Approved-format precedent:** VHH-based bispecific antibodies review, J Immunother Cancer Pract, PMC11057648  
  Caplacizumab: two VHH separated by three-alanine linker, short half-life 16-27 h; ozoralizumab: two anti-TNHa VHH plus anti-HSA VHH with G4S linkers, half-life 18 d; gefurulimab: anti-C5 VHH fused to anti-HSA VHH via G4Sx3; EGFR VHH 7D12 N-terminal position favored over Vd12 position in 6H4-7D12 constructs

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
**Directory:** `results/task_001_tandem_vhh_domain_order_linker_design/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_001_tandem_vhh_domain_order_linker_design`
- Environment: `nanobody_bispecific_design`
- [Benchmark reference](../../benchmark/definitions/task_001_tandem_vhh_domain_order_linker_design/reference.md)
- [Execution records](../../runs/task_001_tandem_vhh_domain_order_linker_design/)

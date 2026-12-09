# Task: task_004_albumin_extended_bispecific_nanobody

**Albumin-binding-arm bispecific nanobody for half-life extension**

## Description

Design a bispecific construct fusing an anti-albumin VHH half-life-extension arm to a target-binding VHH with a declared linker. Verify separation of the albumin site from the target site, assess fusion geometry and linker variants, and rank candidates by predicted exposure-relevant properties with experimental pharmacokinetic references retained as separate provenance.

## Target and references

- **Pinned Targets & Complexes:** Human TNF-α (Ozoralizumab / ATN-103 VHH, [PDB 5M2J](https://www.rcsb.org/structure/5M2J)) × Human Serum Albumin (HSA, anti-HSA VHH [PDB 5VNW](https://www.rcsb.org/structure/5VNW))
- declared target-binding VHH with complex
- anti-albumin VHH reference with mapped albumin epitope
- human serum albumin structure
- declared linker variants and fusion topology

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Build and evaluate fusion candidates; verify albumin-site engagement and retained target binding; report in silico predictions separately from the published in vivo PK references.

## Published and methodological sources

- **Source:** Kraft et al., A resource of high-quality and versatile nanobodies for drug delivery, iScience (2021), https://doi.org/10.1016/j.isci.2021.103044  
  NbHSA repertoire with mapped epitopes, tetrameric HSA-Nb complex structure, thermostability and binding kinetics, cross-species reactivity; half-lives prolonged 771-fold versus short-lived control nanobodies in HSA mice; PK positively correlates with albumin affinity at endosomal pH; Duraleukin NbHSA-cytokine fusions
- **Source:** Pre-Clinical Intravenous Serum Pharmacokinetics of Albumin Binding and Non-Half-Life Extended Nanobodies, Toxins (2012), https://doi.org/10.3390/toxins4030141  
  Monomeric irrelevant nanobody clearance 2.0 mL/min/kg approximating glomerular filtration rate; anti-albumin linkage gave 376-fold clearance decrease and 4.9 d terminal half-life matching species albumin half-life; principles hold across mono-, di- and trimeric formats in mice, rabbits and cynomolgus monkeys
- **Source:** Affinity- and Format-Dependent Pharmacokinetics of 89Zr-Labeled Albumin-Binding VHH Constructs, Pharmaceuticals (2026), https://doi.org/10.3390/ph19010120  
  Four monovalent albumin-binding VHHs (KD ~1-1000 nM) plus two bivalent constructs; nanomolar binders reach maximal exposure with a threshold near KD < ~100 nM; valency effects negligible at high affinity but pronounced at low affinity
- **Source:** Li et al., Half-life extension of single-domain antibody-drug conjugates by albumin binding moiety enhances antitumor efficacy, MedComm (2024), https://doi.org/10.1002/mco2.557  
  n501-alphaHSA fused via (G4S)3 and (G4S)4 linkers; s224c cysteine mutant for MMAE conjugation; 10-fold extended half-life in wild-type mice and 5-fold in tumor models; yield 7.35 mg/L for the (G4S)4 form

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
**Directory:** `results/task_004_albumin_extended_bispecific_nanobody/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_004_albumin_extended_bispecific_nanobody`
- Environment: `nanobody_bispecific_design`
- [Benchmark reference](../../benchmark/definitions/task_004_albumin_extended_bispecific_nanobody/reference.md)
- [Execution records](../../runs/task_004_albumin_extended_bispecific_nanobody/)

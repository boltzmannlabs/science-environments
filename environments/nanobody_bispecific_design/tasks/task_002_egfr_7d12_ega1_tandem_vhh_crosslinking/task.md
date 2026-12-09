# Task: task_002_egfr_7d12_ega1_tandem_vhh_crosslinking

**EGFR 7D12 x EGA1 tandem VHH design with dual-epitope cross-linking geometry**

## Description

Design a tandem VHH binding two distinct EGFR epitopes with 7D12 and EGA1 reference binders. Evaluate hotspot pass rate, CDR interaction pass rate, geometry pass rate and Rosetta interface energy against the reference complexes, including whether the arms can cross-link two receptor molecules rather than binding one.

## Target and references

- PDB 4KRL (7D12-EGFR) and 4KRO (EGA1-EGFR) complexes
- predicted or retrieved full-length EGFR structure
- declared hotspot residue sets per arm
- reference Rosetta interface energies for both arms

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Generate tandem VHH designs satisfying per-arm hotspot and CDR interaction criteria without severe clashes; report the four OFAntibody-style pass rates and the cross-linking geometric argument explicitly.

## Published and methodological sources

- **Source:** OFAntibody: De novo design of monoclonal and bispecific antibodies, arXiv 2610.09548  
  EGFR 7D12xEgA1 tandem VHH task from PDB 4KRL and 4KRO; (GGGGS)4 linker in 4KRL-linker-4KRO order; 100 sampled structures x 8 ProteinMPNN sequences; Rosetta side-chain packing; hotspot pass 100%, CDR interaction pass 68%, energy pass 13%; hotspot satisfied when min Ca-to-arm-atom distance <9 A with >60% coverage per interface; energy pass when both arms <= reference Rosetta interface energy
- **Source:** Engineering tandem VHHs to target different epitopes to enhance antibody-dependent cell-mediated cytotoxicity, PMC13145349  
  7D12 and EGA1 crystal structures 4KRL/4KRO; 43 A distance between 7D12 C-term and EGA1 N-term when bound to one EGFR versus ~38 A inter-VHH distance, so tandem arms prefer two distinct EGFR molecules; GGGGSGGGGS linker; tandem format gave stronger ADCC than mono/bivalent formats
- **Method:** Rosetta InterfaceAnalyzer, https://docs.rosettacommons.org/  
  Interface energies, burial and packing assessment with defined chain groups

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
**Directory:** `results/task_002_egfr_7d12_ega1_tandem_vhh_crosslinking/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_002_egfr_7d12_ega1_tandem_vhh_crosslinking`
- Environment: `nanobody_bispecific_design`
- [Benchmark reference](../../benchmark/definitions/task_002_egfr_7d12_ega1_tandem_vhh_crosslinking/reference.md)
- [Execution records](../../runs/task_002_egfr_7d12_ega1_tandem_vhh_crosslinking/)

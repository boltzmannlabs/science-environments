# Task: task_001_rsv_site3_epitope_targeted_vhh_design

**RSV fusion site III epitope-targeted de novo VHH design**

## Description

Design VHH candidates against the RSV fusion protein site III epitope using hotspot-conditioned backbone generation and CDR sequence design on a declared humanized VHH framework. Filter with self-consistency and interface confidence, then evaluate aggregation propensity, humanness, interface energy and design validity.

## Target and references

- 7LUC RSV fusion protein trimer (chains A, B, C)
- 3EAK chain A humanized VHH framework (NbBCII10-family, observed variable-domain residues 1-127)
- declared site III hotspot residues with author numbering

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Design new VHH candidates against RSV site III; evaluate SAP-style aggregation, OASis-style humanness, interface energy and design validity against the native framework reference.

## Published and methodological sources

- **Source:** Atomically accurate de novo design of antibodies with RFdiffusion, Nature 649, 183-193 (2026), https://doi.org/10.1038/s41586-025-09721-5; open text PMC10983868  
  RSV site III campaign: 9000 yeast-display designs; best SPR KD 1.4 uM; RF2 design-consistency Ca RMSD <2 A and interaction pAE <10 A joint filter; AF3 whole-complex Ca RMSD <5 A and ipTM >0.5 alternative filter; 200 backbones x 8 ProteinMPNN sequences per backbone
- **Method:** RFantibody / fine-tuned RFdiffusion antibody design lineage, https://github.com/RosettaCommons/RFantibody  
  Fine-tuned antibody RFdiffusion is required for hotspot targeting and framework recapitulation; vanilla RFdiffusion is significantly worse for VHHs (Extended Data Fig. 1)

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
**Directory:** `results/task_001_rsv_site3_epitope_targeted_vhh_design/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_001_rsv_site3_epitope_targeted_vhh_design`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_001_rsv_site3_epitope_targeted_vhh_design/reference.md)
- [Execution records](../../runs/task_001_rsv_site3_epitope_targeted_vhh_design/)

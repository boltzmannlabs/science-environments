# Task: task_016_intrabody_conversion_pipeline_benchmark

**AI-assisted antibody-to-intrabody conversion pipeline benchmark**

## Description

Convert existing antibody sequences into functional intrabodies using an ANARCI + AlphaFold2/LocalColabFold + ProteinMPNN pipeline that optimizes framework regions while preserving epitope-binding CDRs; evaluate conversion success rate and pLDDT improvement on declared antibody sets.

## Target and references

- declared set of antibody sequences for conversion (peptide binders, histone-modification binders)
- ANARCI numbering and CDR boundary definitions
- declared ProteinMPNN fixed-region and sampling parameters

**Antibody format:** Single-domain VHH / scFv intrabody constructs
**Objective:** Run the annotation-prediction-redesign pipeline per input sequence; compute pLDDT improvement and structural fidelity metrics; report conversion success accounting; retain per-design edit traces and failure reasons.

## Published and methodological sources

- **Source:** AI-assisted protein design to rapidly convert antibody sequences to intrabodies targeting diverse peptides and histone modifications, Sci Adv (2025), https://pmc.ncbi.nlm.nih.gov/articles/PMC12758555/  
  Pipeline integrating antibody domain annotation (ANARCI), AlphaFold2 (via LocalColabFold + MMseqs2) and ProteinMPNN with live-cell screening; framework regions optimized while CDR-proximal regions held fixed; successfully converted 19 of 26 antibody sequences into functional scFv intrabodies including a panel targeting diverse histone modifications for chromatin imaging; 18 of the 19 had failed conversion by the standard approach; M2 anti-FLAG scFv run produced 15 designs with considerably improved pLDDT scores vs original and loop-grafted versions; AlphaFold2-predicted structures of designs closely matched the original model.
- **Source:** BPS2025 - Enhancing antibody design using RFdiffusion and ProteinMPNN for novel intrabody generation, Biophys J (2025), https://doi.org/10.1016/j.bpj.2024.01924-6  
  RFdiffusion and ProteinMPNN assessed for recapitulating CDRs of an experimentally validated intracellular antibody against SARS-CoV-2 nucleocapsid protein; RFdiffusion regenerates CDR loop structures against bound epitope with relatively low RMSD; ProteinMPNN generates significantly different CDR sequences from wild-type with most positions heterogeneous; consensus designs yield potential different binding modes vs original intrabody.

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
**Directory:** `results/task_016_intrabody_conversion_pipeline_benchmark/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_016_intrabody_conversion_pipeline_benchmark`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_016_intrabody_conversion_pipeline_benchmark/reference.md)
- [Execution records](../../runs/task_016_intrabody_conversion_pipeline_benchmark/)

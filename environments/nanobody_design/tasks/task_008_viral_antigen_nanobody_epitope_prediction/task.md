# Task: task_008_viral_antigen_nanobody_epitope_prediction

**Viral antigen-nanobody epitope prediction benchmark (Boltz-2, Chai-1, AlphaFold3)**

## Description

Predict viral antigen-nanobody complex structures using Boltz-2, Chai-1 and AlphaFold3 on post-AF3-cutoff viral complexes; evaluate interface DockQ success, ipTM confidence cutoffs and the effect of N-glycosylation on epitope identification.

## Target and references

- 40 curated viral antigen-nanobody complexes (alphaviruses, coronaviruses, filoviruses, lentiviruses, henipaviruses, norovirus, influenza) deposited post-AF3 training cutoff
- VHH sequence and antigen sequence pairs
- declared N-glycosylation sites and multimeric state for each antigen

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Generate per-model predictions with declared seed counts; compute interface DockQ for each predicted structure; report success rates and confidence-metric thresholds; evaluate glycosylation and multimer state effects on epitope prediction.

## Published and methodological sources

- **Source:** Benchmarking Machine Learning Models for Viral Nanobody Epitope Prediction, J Chem Inf Model (2026), https://pubs.acs.org/doi/10.1021/acs.jcim.6c02430  
  40 unique nanobody-viral antigen complexes deposited post-AF3 training cutoff; AF3 success rate 33% single seed rising to 65% with 100 seeds, Boltz-2 18%, Chai-1 30%; interface DockQ >0.23 defines success; strict ipTM cutoff of 0.8 or combination ipTM≥0.6 with CDR3 loop pLDDT≥60 reliably excludes incorrect predictions; N-glycosylation and antigen multimeric state decisive for epitope success; VEEV-neutralizing nanobody library ranking and CC3 broadly neutralizing nanobody epitope mapping across alphavirus homologs.
- **Method:** Boltz-2, Chai-1, AlphaFold3 structure prediction lineage  
  Predicted complex structures with interface confidence metrics (ipTM, pLDDT); DockQ-based success criterion; per-seed sampling for AF3.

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
**Directory:** `results/task_008_viral_antigen_nanobody_epitope_prediction/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_008_viral_antigen_nanobody_epitope_prediction`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_008_viral_antigen_nanobody_epitope_prediction/reference.md)
- [Execution records](../../runs/task_008_viral_antigen_nanobody_epitope_prediction/)

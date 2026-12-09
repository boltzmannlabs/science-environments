# Task: task_011_competitive_nanobody_candidate_ranking_benchmark

**Competitive nanobody candidate ranking benchmark (13 tasks, 12 targets)**

## Description

Run a competitive candidate-ranking benchmark: generate nanobody designs against multiple targets and rank all candidates from all methods jointly under a unified scoring framework; report Top-5 enrichment and average/median rank against the published reference numbers.

## Target and references

- 12-target benchmark antigen set (viral, cytokine, cancer, coagulation, immune receptor classes) with declared hotspot constraints
- four declared VHH structural frameworks per target
- declared candidate generation budget per method

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Generate or collect candidate designs per target; score the joint pool under one declared framework; compute Top-5 enrichment, average and median rank per method; report per-target breakdowns; retain reference numbers separately from newly computed values.

## Published and methodological sources

- **Source:** De novo design of monoclonal and bispecific antibodies with OFAntibody, arXiv 2610.09548 (2026), https://arxiv.org/abs/2610.09548  
  Nanobody design benchmark of 13 design tasks across 12 targets covering viral antigens (SARS-CoV-2 RBD, SARS-CoV-2 Core, influenza HA), soluble inflammatory factors (TNFα, TSLP, IL-33), cancer-immunotherapy targets (HER2, EGFR, PD-L1), coagulation target VWF-A1, and membrane proteins/immune receptors (CCR8, NKp30, LGR4); predefined hotspot constraints and four VHH structural frameworks per task; competitive ranking strategy where candidates from all methods are evaluated jointly rather than independently; reference values: OFAntibody Top-5 enrichment 41.5% (5.39-fold over RFantibody), average rank 270.3 vs 301.8 and median rank 250 vs 300 for RFantibody.
- **Method:** IgGM, BoltzGen, PPIFlow, RFantibody, AnewOmni comparison lineage  
  Joint candidate pool per target; unified scoring; Top-K enrichment and rank statistics as primary metrics.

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
**Directory:** `results/task_011_competitive_nanobody_candidate_ranking_benchmark/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_011_competitive_nanobody_candidate_ranking_benchmark`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_011_competitive_nanobody_candidate_ranking_benchmark/reference.md)
- [Execution records](../../runs/task_011_competitive_nanobody_candidate_ranking_benchmark/)

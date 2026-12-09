# Task: task_009_nanobody_humanization_nativeness_scoring

**Nanobody nativeness scoring for hit selection and humanization**

## Description

Score nanobody nativeness (likelihood of belonging to natural distribution) using AbNatiV deep learning tool; evaluate correlation with immunogenicity risk and developability properties on clinical-stage nanobody panels.

## Target and references

- **Pinned Clinical-Stage Nanobody Panel (AbNatiV Benchmark):** Caplacizumab ([PDB 7EOW](https://www.rcsb.org/structure/7EOW)), Ozoralizumab, Envafolimab ([PDB 5JDS](https://www.rcsb.org/structure/5JDS)), Sonelokimab, and VHH72 ([PDB 6WAQ](https://www.rcsb.org/structure/6WAQ)) — AbNatiV VHH nativeness & immunogenicity benchmark
- **Clinical-stage nanobody panel:** Published nanobody sequences with experimentally measured immunogenicity endpoints (T-cell epitope assays, anti-drug antibody incidence from clinical trials) and developability properties (solubility, aggregation, thermal stability); calibration sets from clinical programs
- **AbNatiV model:** Deep learning nativeness scorer (https://github.com/PhEMisTa/AbNatiV); pre-trained weights, scoring protocol, and per-residue nativeness contribution outputs; model version and training data provenance
- **Humanization variant panel:** Paired wild-type and humanized nanobody sequences for nativeness shift analysis; framework region mutations annotated; humanization strategies from published sources (Verniers et al. 2024 benchmark)

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Compute nativeness scores per sequence; report correlation with immunogenicity and developability endpoints; evaluate nativeness shift after humanization; retain model version and assay protocol provenance.

## Published and methodological sources

- **Source:** Assessing antibody and nanobody nativeness for hit selection and humanization with AbNatiV, Nat Mach Intell 5, 589-602 (2023), https://doi.org/10.1038/s42256-023-00778-3  
  AbNatiV: deep learning tool for assessing nativeness of antibodies and nanobodies (likelihood of belonging to distribution of naturally occurring sequences); immune-system-derived antibodies tend to have favourable properties in vivo including long half-life, low reactivity with self-antigens and low toxicity; nativeness score correlates with immunogenicity risk and developability; calibrated on clinical-stage nanobody panels; humanization strategies informed by nativeness scores.
- **Method:** AbNatiV deep learning nativeness scorer  
  Sequence-based nativeness score (log-likelihood under natural distribution); per-residue nativeness contribution; correlation with experimental immunogenicity and developability assays.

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
**Directory:** `results/task_009_nanobody_humanization_nativeness_scoring/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_009_nanobody_humanization_nativeness_scoring`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_009_nanobody_humanization_nativeness_scoring/reference.md)
- [Execution records](../../runs/task_009_nanobody_humanization_nativeness_scoring/)

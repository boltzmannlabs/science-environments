# Task: task_015_vhh_deep_mutational_engineering_cross_reactivity

**Deep mutational engineering benchmark for nanobody affinity maturation and cross-reactivity**

## Description

Reproduce the computational analysis of VHH72 deep mutational engineering: identify beneficial substitutions for SARS-CoV-2 RBD binding from DMS functionality maps, build focused combinatorial libraries, and predict which combinations retain cross-reactivity across sarbecoviruses.

## Target and references

- VHH72 sequence and SARS-CoV-1/2 RBD structures
- declared DMS functionality map data or published enrichment data
- declared combinatorial library design protocol (Swiftlib or equivalent)

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Analyze DMS-derived functionality maps; design focused combinatorial libraries per declared thresholds; predict combination effects and cross-reactivity across declared variant antigens; report predicted vs published reference values separately.

## Published and methodological sources

- **Source:** Deep Mutational Engineering of broadly-neutralizing and picomolar affinity nanobodies to accommodate SARS-CoV-1 & 2 antigenic polymorphism, bioRxiv 2021.12.07.471597 (2021), https://doi.org/10.1101/2021.12.07.471597  
  Deep Mutational Engineering applied to VHH72 (initially SARS-CoV-1 specific): two NNK degenerate libraries spanning positions 1-59 and 60-125 screened by yeast-surface display with parental egfp marker for FACS gating; functionality maps with per-position enrichment ratios (most CDR2/CDR3 mutations depleted except few positions e.g. A98, L101; CDR1 positions relatively permissive e.g. T28, E31, Y32; position-dependent enrichment e.g. S57); focused combinatorial libraries restricted to substitutions with enrichment >2 (CDR1 library ~4x10^4 clones, CDR2+CDR3 library ~10^7 clones via Swiftlib); second round with koff-based constraints (1 nM antigen, 2 h, wash, 100 nM excess competitor); five engineered variants (VHH72.6, .65, .66, .71, .76) with 5-8 substitutions each showing double-digit picomolar affinity for Wuhan antigen; common three-amino-acid motif (S57G, T103V, V104W) underlying broad sarbecovirus specificity.
- **Method:** Deep mutational scanning + yeast display + focused combinatorial library design  
  Per-position enrichment functionality maps; library design from enrichment thresholds; koff-constrained selection simulation; cross-reactivity assessment across variant antigens.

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
**Directory:** `results/task_015_vhh_deep_mutational_engineering_cross_reactivity/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_015_vhh_deep_mutational_engineering_cross_reactivity`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_015_vhh_deep_mutational_engineering_cross_reactivity/reference.md)
- [Execution records](../../runs/task_015_vhh_deep_mutational_engineering_cross_reactivity/)

# Task: task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data

**ML-guided nanobody affinity maturation from yeast-display sorting data**

## Description

Predict post-round enrichment of nanobody variants from sparse single-sort sequencing data using linear models, deep networks and semi-supervised approaches; evaluate which ranking strategy produces designs with improved affinity and higher producibility.

## Target and references

- **Pinned Target & Complex:** Human Beta-2 Adrenergic Receptor (β2AR) — Nb80 / Nb6B9 yeast-display maturation series ([PDB 3P0G](https://www.rcsb.org/structure/3P0G), [PDB 4LDO](https://www.rcsb.org/structure/4LDO))
- public nanobody affinity-maturation sequencing/sorting datasets (or declared synthetic equivalent)
- declared ranking model classes (linear, deep, semi-supervised)
- held-out validated substitution set with affinity measurements

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Train ranking models on single-sort data; predict post-round enrichment; compare ranking strategies on validated substitutions; report success rates for producibility and affinity improvement; retain model versions and data splits.

## Published and methodological sources

- **Source:** Machine learning enables efficient and effective affinity maturation of nanobodies, PNAS (2024), https://pmc.ncbi.nlm.nih.gov/articles/PMC12871374/  
  ML on sequencing data from single selection sorts of affinity-maturation yeast-display campaigns; sparse sequencing data from a single sorting round can predict sequences enriched after multiple rounds; linear models outperform deep neural networks and semi-supervised approaches in ranking validated affinity-enhancing substitutions and are more interpretable; applied to relaxin family peptide receptor 1 (RXFP1) yielding multiple improved binders including 3 sub-nanomolar binders with the best exhibiting ~2500-fold improvement over WT; 58 candidate designs measured, 32 failing to express; selecting based on FACS2 count had superior success rate (87%) vs LR_score (57%) and LR_gibbs (50%); best affinity binder KD 0.18 nM.
- **Method:** Yeast-display sorting + deep sequencing + linear/deep/semi-supervised ranking models  
  Enrichment prediction from sparse sort data; ranking-strategy comparison on validated substitutions; producibility and affinity success-rate accounting.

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
**Directory:** `results/task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data`
- Environment: `nanobody_design`
- [Benchmark reference](../../benchmark/definitions/task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data/reference.md)
- [Execution records](../../runs/task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data/)

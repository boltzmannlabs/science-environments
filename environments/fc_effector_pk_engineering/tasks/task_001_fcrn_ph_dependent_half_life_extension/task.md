# Task: task_001_fcrn_ph_dependent_half_life_extension

**pH-Dependent FcRn Binding for Half-Life Extension (YTE / LS Benchmark)**

## Description

Evaluate and design IgG1 CH2–CH3 variants that strengthen FcRn binding at endosomal pH 6.0 while maintaining rapid dissociation at serum pH 7.4, benchmarked against clinical half-life-extending variants (YTE: M252Y/S254T/T256E; LS: M428L/N434S).

## Target

**Domain Context:** IgG1 Fc – human FcRn recycling interface (His310/His435 pH switch)\
**Evaluated Property / Endpoint:** pH 6.0 FcRn affinity gain vs. pH 7.4 dissociation preservation (ddG_pH6 - ddG_pH7.4)\
**Molecular Format:** Human IgG1 Fc homodimer + FcRn/beta2m complex\
**Primary Reference / Dataset:** Dall'Acqua et al. (2006) YTE + Zalevsky et al. (2010) LS + FcGPT FcRn DMS profiles\
**Objective:** Predict and design pH-selective FcRn-enhancing variants without pH 7.4 trapping

## Starting Inputs

- Load human IgG1 Fc–FcRn crystal complex (e.g., PDB 4N0U) with EU residue numbering.
- Include WT IgG1, YTE, LS and pH-7.4-trapping negative controls.

## Design Constraints

- Explicitly model protonation state differences between pH 6.0 and pH 7.4 (especially His310, His435, His436).
- Flag any variant that increases pH 7.4 retention (known to shorten half-life in vivo).

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| pH selectivity | Delta-ddG(pH 6.0) vs. Delta-ddG(pH 7.4) | Matched protonation protocol across WT, YTE, LS and designed variants. |
| Thermostability | CH2/CH3 folding ddG (kcal/mol) | Flag destabilization >1.5 kcal/mol (known YTE CH2 Tm trade-off). |

Source references: Dall'Acqua et al., *J Biol Chem* 281:23514 (2006, PMID: 16793771); Zalevsky et al., *Nat Biotechnol* 28:157 (2010); Irvine et al. *FcGPT* (bioRxiv 2025/2026).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_001_fcrn_ph_dependent_half_life_extension/reference.md).

## Expected Output

**Format:** `fc_engineering_bundle`\
**Directory after execution:** `results/task_001_fcrn_ph_dependent_half_life_extension/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_001_fcrn_ph_dependent_half_life_extension/<run_id>/` and configuration under `config/tasks/task_001_fcrn_ph_dependent_half_life_extension/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Never use a pH-blind predictor to claim pH-dependent FcRn selectivity.

## Repository traceability

- task_id: `task_001_fcrn_ph_dependent_half_life_extension`
- Environment: `fc_effector_pk_engineering`
- [Benchmark reference](../../benchmark/definitions/task_001_fcrn_ph_dependent_half_life_extension/reference.md)
- [Execution records](../../runs/task_001_fcrn_ph_dependent_half_life_extension/)

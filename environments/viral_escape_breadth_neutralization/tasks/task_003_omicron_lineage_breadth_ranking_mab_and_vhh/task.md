# Task: task_003_omicron_lineage_breadth_ranking_mab_and_vhh

**SARS-CoV-2 Multi-Variant Breadth Ranking (Wuhan through Omicron/JN.1)**

## Description

Rank a panel of monoclonal antibodies and nanobodies by binding retention across a sequential multi-variant SARS-CoV-2 RBD panel (Ancestral, Beta, Delta, BA.1, BA.5, XBB.1.5, JN.1).

## Target

**Domain Context:** Multi-lineage antigenic drift breadth evaluation\
**Evaluated Property / Endpoint:** Per-variant binding retention and overall breadth count (variants retained)\
**Molecular Format:** Mixed mAb Fab/Fv and VHH nanobody panel\
**Primary Reference / Dataset:** CoV-AbDab + published multi-variant neutralization/SPR panels (e.g., Cao et al. / Bloom Lab / LmPro-Nano VHH panels)\
**Objective:** Predict which mAbs and VHHs retain broad binding across extreme combinatorial drift

## Starting Inputs

- Load mAb/VHH sequences, ancestral complexes, and multi-mutation variant RBD sequences.

## Design Constraints

- Model full combinatorial variant RBD sequences (do not assume strict additivity of single-point ddG without declaring it).
- Report mAb and VHH subsets both separately and combined.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Per-variant ranking | Spearman rho against experimental log-Kd / IC50 fold-change | Per lineage (BA.1, XBB.1.5, JN.1). |
| Breadth classification | AUROC for pan-Omicron retention | Evaluated at declared fold-loss cutoff. |

Source references: Raybould et al., *CoV-AbDab* (*Bioinformatics* 2021); Cao et al. (*Nature* 2022–2024); LmPro-Nano VHH Omicron studies (2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_003_omicron_lineage_breadth_ranking_mab_and_vhh/reference.md).

## Expected Output

**Format:** `viral_breadth_bundle`\
**Directory after execution:** `results/task_003_omicron_lineage_breadth_ranking_mab_and_vhh/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_003_omicron_lineage_breadth_ranking_mab_and_vhh/<run_id>/` and configuration under `config/tasks/task_003_omicron_lineage_breadth_ranking_mab_and_vhh/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Explicitly label predicted binding retention as a computational proxy, not measured live-virus neutralization.

## Repository traceability

- task_id: `task_003_omicron_lineage_breadth_ranking_mab_and_vhh`
- Environment: `viral_escape_breadth_neutralization`
- [Benchmark reference](../../benchmark/definitions/task_003_omicron_lineage_breadth_ranking_mab_and_vhh/reference.md)
- [Execution records](../../runs/task_003_omicron_lineage_breadth_ranking_mab_and_vhh/)

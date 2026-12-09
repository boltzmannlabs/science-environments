# Task: task_003_omicron_lineage_breadth_ranking_mab_and_vhh

**SARS-CoV-2 Multi-Variant Breadth Ranking (Wuhan through Omicron/JN.1)**

## Description

Rank a panel of monoclonal antibodies and nanobodies by binding retention across a sequential multi-variant SARS-CoV-2 RBD panel (Ancestral, Beta, Delta, BA.1, BA.5, XBB.1.5, JN.1).

## Target

**Target:** SARS-CoV-2 Spike RBD Multi-Variant Panel (Wuhan, Beta, Delta, BA.1, BA.5, XBB.1.5, JN.1)\
**Reference Binders:** CoV-AbDab clinical mAbs (S309, REGN10933/10987, LY-CoV1404) & VHH nanobodies (VHH72 [PDB 6WAQ](https://www.rcsb.org/structure/6WAQ), Nb21)\
**Reference Dataset:** CoV-AbDab + Cao et al. / Bloom Lab multi-variant panels\
**Antibody Format:** Mixed paired mAb Fab/Fv and single-domain VHH panel\
**Objective:** Predict per-lineage binding retention and pan-Omicron breadth across combinatorial antigenic drift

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

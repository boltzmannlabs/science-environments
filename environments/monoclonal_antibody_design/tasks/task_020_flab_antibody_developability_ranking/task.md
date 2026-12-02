# Task: task_020_flab_antibody_developability_ranking

**VEGF / G6.31: Antibody Expression Ranking**

## Description

Rank the anti-human-VEGF G6.31 variants in the FLAb Koenig 2017 expression dataset. Compute paired-sequence scores and evaluate them against the source expression-enrichment measurements. Return a frozen ranking and signed Pearson, Spearman and Kendall correlations, with direct comparison to the released ProGen2-Small results for this dataset.

## Target

**Antigen Context:** Human VEGF; anti-VEGF antibody G6.31\
**Evaluated Property:** Expression enrichment in the source assay\
**Reference Antibody:** G6.31 parent in the Koenig 2017 study\
**Source Dataset:** `data/expression/koenig2017mutational_er_g6.csv` in FLAb\
**Candidate Set:** 4,275 complete heavy/light sequence pairs in the verified source CSV\
**Antibody Format:** Source paired variable-domain construct\
**Evaluation Label:** `fitness`, which retains the source `enrichment ratio` values\
**Objective:** Computational expression ranking within one anti-VEGF antibody lineage

## Starting Inputs

- Load the pinned expression CSV using its `heavy`, `light`, `enrichment ratio` and `fitness` columns. Preserve complete paired sequences and assign stable IDs from source row number plus paired-sequence hash.
- Use the 4,275 data rows in the verified CSV as the evaluation population; the source metadata reports 4,276 and must not override the actual file count.
- Use the paper-reported `Koenig G6 Exp.` correlations and scoring conventions cited by the matching benchmark. A complex structure is not required for this sequence-based expression endpoint.

## Design Constraints

- Score supplied sequence pairs without redesign. Expression is the endpoint; VEGF recognition, thermostability and clinical immunogenicity are separate measurements.
- Keep raw model scores and source fitness values. Declare score transformations and signs before calculating correlations; do not replace signed correlations with their absolute values.
- For comparison with the released ProGen2-Small values, reproduce the source chain treatment, perplexity calculation, sequence population and score orientation.
- Use zero-shot scoring for the primary comparison. Report any fitted predictor under a separate declared split; a random split within one parent lineage is not evidence of generalization across antibody families.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Linear agreement | Signed Pearson r | Use finite model scores and source expression fitness on matched rows. |
| Rank agreement | Signed Spearman ρ and Kendall τ | Use the same row population and source tie convention. |
| Selection and coverage | Top-20 pairs, ranks and scored counts | Freeze model ordering before exposing experimental labels and retain failed-row accounting. |

Source references: [FLAb preprint, 2024](https://doi.org/10.1101/2024.01.13.575504), [FLAb2 preprint, 2025](https://doi.org/10.64898/2025.12.27.696706), [Graylab/FLAb @ `e05e3f013578`](https://github.com/Graylab/FLAb/tree/e05e3f0135783ffb7de412df6a1467e7a0031911).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_020_flab_antibody_developability_ranking/reference.md).

## Expected Output

**Format:** `antibody_assessment_bundle`\
**Directory after execution:** `results/task_020_flab_antibody_developability_ranking/<run_id>/`

The following files describe the required deliverables for a future recorded run:

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope and supporting artifact links.
- `candidates.csv`: complete candidate or variant inventory with stable IDs and scoring status.
- `shortlist.csv`: selected candidates, their ranks and the declared selection rule.
- `sequences.fasta`: paired VH/VL sequence records linked to candidate IDs.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `structures/`: generated or evaluated models when structural methods are used.
- `raw/`: native tool outputs and numerical scoring evidence.

For a completed run, retain methods and prepared inputs under `runs/task_020_flab_antibody_developability_ranking/<run_id>/` and Agent-Scientist settings under `config/tasks/task_020_flab_antibody_developability_ranking/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

The matching benchmark folder currently contains the published `reference.md`. Add `comparison.md` and `figures/` only after a completed calculation supplies the results.

## Important Instructions

- Select computational methods independently; ProGen2-Small is a source comparator.
- Compare this expression panel with the source expression correlations, keeping broader FLAb endpoints separately identified.
- Expression ranking does not demonstrate improved VEGF binding or measured production yield for an untested variant.

## Repository traceability

- task_id: `task_020_flab_antibody_developability_ranking`
- Environment: `monoclonal_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_020_flab_antibody_developability_ranking/reference.md)
- [Execution records](../../runs/task_020_flab_antibody_developability_ranking/)

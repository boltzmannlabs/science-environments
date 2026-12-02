# Task: task_019_abbibench_antibody_affinity_ranking

**Angiopoietin-2 / 5A12: Antibody Binding-Enrichment Ranking**

## Description

Rank the released 5A12 antibody variants for binding to human angiopoietin-2 (ANGPT2) using the AbBiBench `5a12_ang2` assay. Score the complete paired-sequence panel with frozen computational methods and assess agreement with its held-out log-enrichment labels. Return the candidate ranking and compare its Spearman correlation with the released assay-specific baselines.

## Target

**Target:** Human angiopoietin-2 (ANGPT2), source assay construct\
**Reference Antibody:** 5A12, the source dual-specificity antibody evaluated here against Ang2\
**Reference Structure:** [PDB 4ZFG](https://www.rcsb.org/structure/4ZFG), with source template chain mapping\
**Source Assay:** `5a12_ang2` in AbBiBench manuscript v3\
**Candidate Set:** 943 source-reported variants: 796 heavy-only, 104 light-only and 43 paired-chain variants\
**Antibody Format:** Source paired VH/VL assay construct\
**Evaluation Label:** Source log enrichment, with higher values indicating stronger binding enrichment\
**Objective:** Within-assay computational ranking of Ang2 recognition

## Starting Inputs

- Retrieve only the `5a12_ang2` panel from the released AbBiBench dataset. Retain its exact source parent VH/VL pair, antigen sequence, candidate IDs, assay labels and structure-template mapping.
- Use the source-prepared experimental template corresponding to 4ZFG for structure-conditioned scores. Confirm sequence correspondence instead of replacing the dataset parent with a similarly named antibody.
- Freeze the selected dataset revision and row manifest. The count of 943 is manuscript-reported; report actual downloaded and successfully scored counts separately.

## Design Constraints

- Score the existing variants without editing their sequences. Keep Ang2 measurements separate from the 5A12 VEGF assay.
- Freeze score definitions, score direction and candidate eligibility before joining evaluation labels. Preserve the supplied enrichment transformation and avoid taking a second logarithm of already transformed labels.
- Return a deterministic top-20 shortlist, using source candidate ID to break score ties. Compute the primary correlation over all eligible matched rows.
- Use the same selected variant population when comparing models. Report failures and missing scores without silently dropping them from coverage summaries.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Binding-enrichment ranking | Spearman ρ on `5a12_ang2` | Compare frozen, consistently oriented scores with source log enrichment. |
| Selection | Top-20 candidate IDs and score ranks | Freeze ordering before revealing source assay outcomes. |
| Coverage | Scheduled, scored and matched variant counts | List failed or excluded rows and compare models on a documented common population. |

Source references: [AbBiBench manuscript v3, 3 November 2026](https://arxiv.org/html/2506.04235v3), [released data](https://huggingface.co/datasets/AbBibench/Antibody_Binding_Benchmark_Dataset), [MSBMI-SAFE/AbBiBench @ `85645eaa9441`](https://github.com/MSBMI-SAFE/AbBiBench/tree/85645eaa94418034ee6ef6e21666b683c142fa02).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_019_abbibench_antibody_affinity_ranking/reference.md).

## Expected Output

**Format:** `antibody_assessment_bundle`\
**Directory after execution:** `results/task_019_abbibench_antibody_affinity_ranking/<run_id>/`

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

For a completed run, retain methods and prepared inputs under `runs/task_019_abbibench_antibody_affinity_ranking/<run_id>/` and Agent-Scientist settings under `config/tasks/task_019_abbibench_antibody_affinity_ranking/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

The matching benchmark folder currently contains the published `reference.md`. Add `comparison.md` and `figures/` only after a completed calculation supplies the results.

## Important Instructions

- Select computational methods independently within available resources.
- This enrichment assay does not provide the direct-Kd labels required for fivefold Kd Precision@k; use its declared ranking endpoint.
- Use source experimental labels only to evaluate the frozen scores. Enrichment ranking does not assign measured Kd to a new sequence.

## Repository traceability

- task_id: `task_019_abbibench_antibody_affinity_ranking`
- Environment: `monoclonal_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_019_abbibench_antibody_affinity_ranking/reference.md)
- [Execution records](../../runs/task_019_abbibench_antibody_affinity_ranking/)

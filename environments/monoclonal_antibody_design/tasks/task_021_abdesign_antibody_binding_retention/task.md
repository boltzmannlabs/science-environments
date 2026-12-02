# Task: task_021_abdesign_antibody_binding_retention

**PD-1: Pembrolizumab and Sasanlimab Binding-Retention Prediction**

## Description

Predict binding retention for the two human PD-1 antibody families in the original AbDesign dataset: pembrolizumab (5GGS) and sasanlimab (6XKR). Score each released HCDR3 point mutant against its own matched parent and structural preparation. Return parent-resolved rankings and evaluate them against the source parent-normalized ELISA ratios.

## Target

**Target:** Human PD-1 (PDCD1); source ELISA antigen is human PD-1 His-tag protein, Invitrogen A42533\
**Reference Antibodies:** Pembrolizumab and sasanlimab, kept as separate parent groups\
**Reference Complexes:** [5GGS](https://www.rcsb.org/structure/5GGS) and [6XKR](https://www.rcsb.org/structure/6XKR)\
**Source Dataset:** Original AbDesign, filtered to `dataset = AbDesign` and `pdb_name` in `5GGS`, `6XKR`\
**Candidate Set:** Source Table 1 reports 51 pembrolizumab and 43 sasanlimab HCDR3 point mutants; retain their WT controls separately\
**Antibody Format:** Paired variable domains in the source human IgG1 assay context\
**Evaluation Label:** Mutant ELISA absorbance divided by its same-plate parent absorbance\
**Objective:** Parent-specific computational binding-retention prediction

## Starting Inputs

- Retrieve the original AbDesign release from the data provider. Select the two PD-1 parent groups and retain source record IDs, complete VH/VL pairs, mutation maps, normalized labels and WT controls.
- Keep the provider’s source-to-prepared chain and IMGT maps for each parent. Use its target construct for scoring and retain the assay construct identity separately from the crystallographic construct.
- Use one structural-preparation track at a time: cleaned native reference, side-chain-remodelled mutants or ABB2-based models. Record the chosen preparation for every prediction.

## Design Constraints

- Score only the released antibody-side single-point HCDR3 variants. Confirm each substitution against its own parent and preserve all other residues.
- Freeze scores and beneficial direction before joining ELISA labels. Keep the two parent baselines independent; their WT normalization does not make them interchangeable reference antibodies.
- Calculate the primary correlations separately for the 5GGS and 6XKR families. Report pooled results only as a secondary, explicitly labelled summary.
- Use the original AbDesign release rather than substituting the later AbDesign 2.0 pembrolizumab dataset, which has different mutations and measurements.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Binding-retention agreement | Pearson r and Spearman ρ for each parent | Compare oriented mutation scores with same-parent normalized ELISA ratios. |
| Preparation sensitivity | Parent-resolved changes in r/ρ across preparations | Use the same mutant intersection for each preparation comparison. |
| Selection and coverage | Top-10 mutants per parent and evaluation counts | Keep WT controls outside mutant correlations and retain failed-row accounting. |

Source references: [AbDesign, mAbs 2025](https://doi.org/10.1080/19420862.2025.2567319), [data provider](https://naturalantibody.com/ab-design/).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_021_abdesign_antibody_binding_retention/reference.md).

## Expected Output

**Format:** `antibody_assessment_bundle`\
**Directory after execution:** `results/task_021_abdesign_antibody_binding_retention/<run_id>/`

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

For a completed run, retain methods and prepared inputs under `runs/task_021_abdesign_antibody_binding_retention/<run_id>/` and Agent-Scientist settings under `config/tasks/task_021_abdesign_antibody_binding_retention/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

The matching benchmark folder currently contains the published `reference.md`. Add `comparison.md` and `figures/` only after a completed calculation supplies the results.

## Important Instructions

- Select methods independently within source-access and computational constraints.
- The source labels describe normalized ELISA binding retention; they are not measured Kd or binding ΔΔG.
- Extract exact parent/model/preparation values from source supplementary results or calculate them on the frozen source records. Broad paper-wide correlation summaries are not PD-1 baseline values.

## Repository traceability

- task_id: `task_021_abdesign_antibody_binding_retention`
- Environment: `monoclonal_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_021_abdesign_antibody_binding_retention/reference.md)
- [Execution records](../../runs/task_021_abdesign_antibody_binding_retention/)

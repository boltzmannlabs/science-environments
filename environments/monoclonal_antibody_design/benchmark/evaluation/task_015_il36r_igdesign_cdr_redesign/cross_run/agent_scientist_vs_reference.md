# Task 15: Agent Scientist vs reference — il36r igdesign cdr redesign

Task **15** · 5 Agent Scientist and 1 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_015_il36r_igdesign_cdr_redesign/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_igdesign_hcdr3_native_reconstruction | Agent Scientist | completed | scientific record | [run](../../../../runs/task_015_il36r_igdesign_cdr_redesign/run_001_igdesign_hcdr3_native_reconstruction/run.json) · [config](../../../../config/tasks/task_015_il36r_igdesign_cdr_redesign/run_001_igdesign_hcdr3_native_reconstruction.json) · [results](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_001_igdesign_hcdr3_native_reconstruction/REPORT.md) |
| run_002_igdesign_hcdr123_native_reconstruction | Agent Scientist | completed | scientific record | [run](../../../../runs/task_015_il36r_igdesign_cdr_redesign/run_002_igdesign_hcdr123_native_reconstruction/run.json) · [config](../../../../config/tasks/task_015_il36r_igdesign_cdr_redesign/run_002_igdesign_hcdr123_native_reconstruction.json) · [results](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_002_igdesign_hcdr123_native_reconstruction/REPORT.md) |
| run_003_antibmpnn_hcdr3_redesign | Agent Scientist | completed | scientific record | [run](../../../../runs/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign/run.json) · [config](../../../../config/tasks/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign.json) · [results](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign/REPORT.md) |
| run_004_antibmpnn_hcdr123_redesign | Agent Scientist | completed | scientific record | [run](../../../../runs/task_015_il36r_igdesign_cdr_redesign/run_004_antibmpnn_hcdr123_redesign/run.json) · [config](../../../../config/tasks/task_015_il36r_igdesign_cdr_redesign/run_004_antibmpnn_hcdr123_redesign.json) · [results](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_004_antibmpnn_hcdr123_redesign/REPORT.md) |
| run_005_boltz2_fv_structural_consistency | Agent Scientist | completed | scientific record | [run](../../../../runs/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency/run.json) · [config](../../../../config/tasks/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency.json) · [results](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency/REPORT.md) |
| run_007_igdesign_boltz2_normal_20261112 | Agent Scientist | partial | chat: task15 | [run](../../../../runs/task_015_il36r_igdesign_cdr_redesign/run_007_igdesign_boltz2_normal_20261112/run.json) · [config](../../../../config/tasks/task_015_il36r_igdesign_cdr_redesign/run_007_igdesign_boltz2_normal_20261112.json) · [results](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_007_igdesign_boltz2_normal_20261112/REPORT.md) |
| run_008_igdesign_antibmpnn_boltz2_audit_normal_20261116 | Agent Scientist | partial | chat: task15_1 | [run](../../../../runs/task_015_il36r_igdesign_cdr_redesign/run_008_igdesign_antibmpnn_boltz2_audit_normal_20261116/run.json) · [config](../../../../config/tasks/task_015_il36r_igdesign_cdr_redesign/run_008_igdesign_antibmpnn_boltz2_audit_normal_20261116.json) · [results](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_008_igdesign_antibmpnn_boltz2_audit_normal_20261116/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## IL-36R: benchmark comparison


Five completed runs compare Spesolimab CDR reconstruction and a fixed 12-design structural panel. IgDesign reaches maximum HCDR3 recovery of 0.8333 in each 100-sample scope. The lowest candidate Fv deviation from the experimental reference is `antibmpnn_hcdr3_top3` (0.4022 Å); the unmodified native control is 0.3178 Å.

### Completed workflows

| Completed run | Method and scope | Saved output |
| --- | --- | --- |
| `run_001_igdesign_hcdr3_native_reconstruction` | IgDesign HCDR3-only reconstruction | 1-shot + 100-sample pool; 101 samples; 3 selected panel members |
| `run_002_igdesign_hcdr123_native_reconstruction` | IgDesign HCDR123 reconstruction | 1-shot + 100-sample pool; 101 samples; 3 selected panel members |
| `run_003_antibmpnn_hcdr3_redesign` | AntiBMPNN HCDR3-only redesign | 40 generated sequences; 3 recorded panel members |
| `run_004_antibmpnn_hcdr123_redesign` | AntiBMPNN HCDR123 redesign | 40 generated sequences; 3 recorded panel members |
| `run_005_boltz2_fv_structural_consistency` | Matched Boltz2 Fv structural evaluation | 12 fixed candidate sequences + 1 unmodified reference; 13 accepted models |

The last run evaluates candidates from the first four runs. It does not generate additional sequences. All candidates preserve the native VL and VH framework.

### Native-sequence recovery

| IgDesign scope | Sampling rule | Samples | HCDR1 AAR ↑ | HCDR2 AAR ↑ | HCDR3 AAR ↑ |
| --- | --- | --- | --- | --- | --- |
| HCDR3 | 1-shot | 1 | — | — | 0.5833 |
| HCDR3 | Per-CDR maximum over 100 | 100 | — | — | 0.8333 |
| HCDR123 | 1-shot | 1 | 0.7500 | 0.6250 | 0.5833 |
| HCDR123 | Per-CDR maximum over 100 | 100 | 1.0000 | 0.7500 | 0.8333 |

The editable VH positions are 26–33, 51–58 and 97–108. The 100-sample row reports each CDR's own maximum; the HCDR123 values 1.0000/0.7500/0.8333 need not belong to a single sequence. Recovery describes sequence reconstruction and is separate from the predictor evaluation below.

### Structural evaluation

The comparator is the prepared experimental 6U6U Fv (VH 119 residues, VL 108). All measurements use backbone N, Cα, C and O atoms after one Kabsch fit on VH and VL framework residues. The fit excludes VH CDRs and VL positions 24–34, 50–56 and 89–97; each region is measured in that common frame without refitting.

| Rank by Fv | Candidate | HCDR3 (Å) ↓ | HCDR123 (Å) ↓ | Fv (Å) ↓ | VH pLDDT (0–100) ↑ |
| --- | --- | --- | --- | --- | --- |
| 1 | `antibmpnn_hcdr3_top3` | 0.7288 | 0.6722 | 0.4022 | 96.41 |
| 2 | `igdesign_hcdr3_top1` | 0.7846 | 0.7970 | 0.4578 | 97.72 |
| 3 | `antibmpnn_hcdr3_top2` | 0.7853 | 0.7756 | 0.4778 | 96.68 |
| 4 | `antibmpnn_hcdr123_top2` | 1.1687 | 0.9794 | 0.4822 | 96.74 |
| 5 | `igdesign_hcdr3_top2` | 0.8909 | 0.9037 | 0.4914 | 97.68 |
| 6 | `antibmpnn_hcdr123_top1` | 1.6640 | 1.2648 | 0.5507 | 97.07 |
| 7 | `igdesign_hcdr123_top1` | 1.0304 | 0.9334 | 0.5538 | 98.15 |
| 8 | `igdesign_hcdr3_top3` | 1.4588 | 1.1483 | 0.5538 | 97.58 |
| 9 | `igdesign_hcdr123_top3` | 0.9898 | 1.0277 | 0.5669 | 98.57 |
| 10 | `antibmpnn_hcdr3_top1` | 1.7788 | 1.3178 | 0.5865 | 96.54 |
| 11 | `igdesign_hcdr123_top2` | 0.6926 | 0.7700 | 0.5912 | 97.88 |
| 12 | `antibmpnn_hcdr123_top3` | 1.7285 | 1.3969 | 0.6374 | 97.01 |

The same-protocol native control gives HCDR3 0.3713 Å, HCDR123 0.4300 Å and Fv 0.3178 Å. The identifiers retain the recorded panel order. IgDesign panel members were selected by ascending cross-entropy loss. AntiBMPNN panel members were selected in descending reported score order; that score is a negative log likelihood, for which lower is preferred. The AntiBMPNN labels therefore identify this fixed evaluated panel and do not claim the best-likelihood sequences from the generation pool.

### Benchmark interpretation

All 12 designs have larger whole-Fv deviation than the matched native control. `antibmpnn_hcdr3_top3` is closest on whole Fv, while `igdesign_hcdr123_top2` has the lowest candidate HCDR3 deviation (0.6926 Å). The candidates span Fv deviation 0.4022–0.6374 Å and VH pLDDT 96.41–98.57. High predicted confidence does not imply native sequence recovery or improved binding.

The released native-control Fv values span 0.3777–1.1768 Å across ABB2, ABB3, ABB3-LM and ESMFold. Their predictor and evaluation protocols differ from this Boltz2 backbone-atom calculation. They are reference context, not evidence of a head-to-head method improvement. Candidate binding affinity was not measured.

### Figures

![Calculated benchmark results](figures/results_comparison.png)

Left: IgDesign per-CDR native AAR (0–1, higher), with separate 1-shot samples and per-CDR maxima over 100 samples. Right: whole-Fv backbone deviation (Å, lower) for the 12 fixed candidates and matched native control, measured against experimental 6U6U.

![Completed workflow and evaluation steps](figures/workflow_results.png)

Four generation runs yield 202 IgDesign samples and 80 AntiBMPNN sequences. Three recorded panel members per route plus the native reference enter one shared Boltz2 evaluation, giving 13 accepted Fv models.

### Saved evidence

- `run_001_igdesign_hcdr3_native_reconstruction`: [metrics](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_001_igdesign_hcdr3_native_reconstruction/metrics.csv), [shortlist](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_001_igdesign_hcdr3_native_reconstruction/shortlist.csv), [report](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_001_igdesign_hcdr3_native_reconstruction/scientific_report.md).
- `run_002_igdesign_hcdr123_native_reconstruction`: [metrics](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_002_igdesign_hcdr123_native_reconstruction/metrics.csv), [shortlist](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_002_igdesign_hcdr123_native_reconstruction/shortlist.csv), [report](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_002_igdesign_hcdr123_native_reconstruction/scientific_report.md).
- `run_003_antibmpnn_hcdr3_redesign`: [metrics](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign/metrics.csv), [shortlist](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign/shortlist.csv), [report](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign/scientific_report.md).
- `run_004_antibmpnn_hcdr123_redesign`: [metrics](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_004_antibmpnn_hcdr123_redesign/metrics.csv), [shortlist](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_004_antibmpnn_hcdr123_redesign/shortlist.csv), [report](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_004_antibmpnn_hcdr123_redesign/scientific_report.md).
- `run_005_boltz2_fv_structural_consistency`: [metrics](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency/metrics.csv), [shortlist](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency/shortlist.csv), [report](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency/scientific_report.md).

[Published reference and metric definitions](../../../definitions/task_015_il36r_igdesign_cdr_redesign/reference.md).

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 2 rows</summary>


Records: `run_001_igdesign_hcdr3_native_reconstruction`.


[benchmark_comparison.csv](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_001_igdesign_hcdr3_native_reconstruction/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | scope | value | comparator | comparator_value | source |
|---|---|---|---|---|---|
| hcdr3_AAR | 100 | 0.8333333333333334 | Native CDR sequence (identity=1 by definition) | 1.0 | raw/hcdr3_100_aar.json |
| hcdr3_AAR | 1shot | 0.5833333333333334 | Native CDR sequence (identity=1 by definition) | 1.0 | raw/hcdr3_1shot_aar.json |


</details>

<details>
<summary>Table 2: scientific table — 6 rows</summary>


Records: `run_002_igdesign_hcdr123_native_reconstruction`.


[benchmark_comparison.csv](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_002_igdesign_hcdr123_native_reconstruction/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | scope | value | comparator | comparator_value | source |
|---|---|---|---|---|---|
| hcdr1_AAR | 100 | 1.0 | Native CDR sequence (identity=1 by definition) | 1.0 | raw/hcdr123_100_aar.json |
| hcdr2_AAR | 100 | 0.75 | Native CDR sequence (identity=1 by definition) | 1.0 | raw/hcdr123_100_aar.json |
| hcdr3_AAR | 100 | 0.8333333333333334 | Native CDR sequence (identity=1 by definition) | 1.0 | raw/hcdr123_100_aar.json |
| hcdr1_AAR | 1shot | 0.75 | Native CDR sequence (identity=1 by definition) | 1.0 | raw/hcdr123_1shot_aar.json |
| hcdr2_AAR | 1shot | 0.625 | Native CDR sequence (identity=1 by definition) | 1.0 | raw/hcdr123_1shot_aar.json |
| hcdr3_AAR | 1shot | 0.5833333333333334 | Native CDR sequence (identity=1 by definition) | 1.0 | raw/hcdr123_1shot_aar.json |


</details>

<details>
<summary>Table 3: scientific table — 7 rows</summary>


Records: `run_003_antibmpnn_hcdr3_redesign`.


[benchmark_comparison.csv](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign/benchmark_comparison.csv). Byte-identical copies are displayed once.


| row_type | predictor_or_member | scope | hcdr1_scrmsd_A | hcdr2_scrmsd_A | hcdr3_scrmsd_A | hcdr123_scrmsd_A | fv_scrmsd_A | source | evaluated_in |
|---|---|---|---|---|---|---|---|---|---|
| published_reference | ABB2 | released Spesolimab positive-control scRMSD (predictor-specific) | 0.6209 | 0.3009 | 0.6636 | 0.5699 | 0.3777 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) | run_005_boltz2_fv_structural_consistency |
| published_reference | ABB3 | released Spesolimab positive-control scRMSD (predictor-specific) | 0.6263 | 0.3967 | 1.1363 | 0.8428 | 0.5498 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) | run_005_boltz2_fv_structural_consistency |
| published_reference | ABB3-LM | released Spesolimab positive-control scRMSD (predictor-specific) | 1.1884 | 0.7102 | 1.2133 | 1.0856 | 0.6509 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) | run_005_boltz2_fv_structural_consistency |
| published_reference | ESMFold | released Spesolimab positive-control scRMSD (predictor-specific) | 1.0185 | 0.6513 | 3.3469 | 2.2844 | 1.1768 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) | run_005_boltz2_fv_structural_consistency |
| this_run | antibmpnn_hcdr3_top3 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 0.7235 | 0.5111 | 0.7288 | 0.6722 | 0.4022 | this run (doc 6afb1751239a6b9f38bf43fe) | run_005_boltz2_fv_structural_consistency |
| this_run | antibmpnn_hcdr3_top2 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 0.893 | 0.619 | 0.7853 | 0.7756 | 0.4778 | this run (doc 6afb1748d29658acc30565ea) | run_005_boltz2_fv_structural_consistency |
| this_run | antibmpnn_hcdr3_top1 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 0.939 | 0.671 | 1.7788 | 1.3178 | 0.5865 | this run (doc 6afb1717445ae94313c45d80) | run_005_boltz2_fv_structural_consistency |


</details>

<details>
<summary>Table 4: scientific table — 7 rows</summary>


Records: `run_004_antibmpnn_hcdr123_redesign`.


[benchmark_comparison.csv](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_004_antibmpnn_hcdr123_redesign/benchmark_comparison.csv). Byte-identical copies are displayed once.


| row_type | predictor_or_member | scope | hcdr1_scrmsd_A | hcdr2_scrmsd_A | hcdr3_scrmsd_A | hcdr123_scrmsd_A | fv_scrmsd_A | source | evaluated_in |
|---|---|---|---|---|---|---|---|---|---|
| published_reference | ABB2 | released Spesolimab positive-control scRMSD (predictor-specific) | 0.6209 | 0.3009 | 0.6636 | 0.5699 | 0.3777 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) | run_005_boltz2_fv_structural_consistency |
| published_reference | ABB3 | released Spesolimab positive-control scRMSD (predictor-specific) | 0.6263 | 0.3967 | 1.1363 | 0.8428 | 0.5498 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) | run_005_boltz2_fv_structural_consistency |
| published_reference | ABB3-LM | released Spesolimab positive-control scRMSD (predictor-specific) | 1.1884 | 0.7102 | 1.2133 | 1.0856 | 0.6509 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) | run_005_boltz2_fv_structural_consistency |
| published_reference | ESMFold | released Spesolimab positive-control scRMSD (predictor-specific) | 1.0185 | 0.6513 | 3.3469 | 2.2844 | 1.1768 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) | run_005_boltz2_fv_structural_consistency |
| this_run | antibmpnn_hcdr123_top2 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 1.0035 | 0.5489 | 1.1687 | 0.9794 | 0.4822 | this run (doc 6afb175f9030bff41644f4f8) | run_005_boltz2_fv_structural_consistency |
| this_run | antibmpnn_hcdr123_top1 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 1.0437 | 0.5971 | 1.664 | 1.2648 | 0.5507 | this run (doc 6afb17589de6b44b075e069f) | run_005_boltz2_fv_structural_consistency |
| this_run | antibmpnn_hcdr123_top3 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 1.336 | 0.7501 | 1.7285 | 1.3969 | 0.6374 | this run (doc 6afb1768445ae94313c45db4) | run_005_boltz2_fv_structural_consistency |


</details>

<details>
<summary>Table 5: scientific table — 20 rows</summary>


Records: `run_005_boltz2_fv_structural_consistency`.


[benchmark_comparison.csv](../../../../results/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency/benchmark_comparison.csv). Byte-identical copies are displayed once.


| row_type | predictor_or_member | scope | hcdr1_scrmsd_A | hcdr2_scrmsd_A | hcdr3_scrmsd_A | hcdr123_scrmsd_A | fv_scrmsd_A | source |
|---|---|---|---|---|---|---|---|---|
| published_reference | ABB2 | released Spesolimab positive-control scRMSD (predictor-specific) | 0.6209 | 0.3009 | 0.6636 | 0.5699 | 0.3777 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) |
| published_reference | ABB3 | released Spesolimab positive-control scRMSD (predictor-specific) | 0.6263 | 0.3967 | 1.1363 | 0.8428 | 0.5498 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) |
| published_reference | ABB3-LM | released Spesolimab positive-control scRMSD (predictor-specific) | 1.1884 | 0.7102 | 1.2133 | 1.0856 | 0.6509 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) |
| published_reference | ESMFold | released Spesolimab positive-control scRMSD (predictor-specific) | 1.0185 | 0.6513 | 3.3469 | 2.2844 | 1.1768 | Spesolimab-IL36R.csv @70431eef0afa (hashed transcription, 2026-11-10) |
| this_run | Boltz-2 reference Fv self-control | reference Fv re-predicted by Boltz-2, framework-aligned vs 6u6u crystal | 0.5299 | 0.3994 | 0.3713 | 0.43 | 0.3178 | this run (doc 6afb16c5d29658acc30565c0) |
| this_run | antibmpnn_hcdr3_top3 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 0.7235 | 0.5111 | 0.7288 | 0.6722 | 0.4022 | this run (doc 6afb1751239a6b9f38bf43fe) |
| this_run | igdesign_hcdr3_top1 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 0.9824 | 0.5787 | 0.7846 | 0.797 | 0.4578 | this run (doc 6afb16ec9de6b44b075e0673) |
| this_run | antibmpnn_hcdr3_top2 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 0.893 | 0.619 | 0.7853 | 0.7756 | 0.4778 | this run (doc 6afb1748d29658acc30565ea) |
| this_run | antibmpnn_hcdr123_top2 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 1.0035 | 0.5489 | 1.1687 | 0.9794 | 0.4822 | this run (doc 6afb175f9030bff41644f4f8) |
| this_run | igdesign_hcdr3_top2 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 1.1315 | 0.6227 | 0.8909 | 0.9037 | 0.4914 | this run (doc 6afb16f4239a6b9f38bf43e3) |
| this_run | antibmpnn_hcdr123_top1 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 1.0437 | 0.5971 | 1.664 | 1.2648 | 0.5507 | this run (doc 6afb17589de6b44b075e069f) |
| this_run | igdesign_hcdr123_top1 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 0.9211 | 0.78 | 1.0304 | 0.9334 | 0.5538 | this run (doc 6afb17029850a93adf684eb6) |
| this_run | igdesign_hcdr3_top3 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 1.0003 | 0.6495 | 1.4588 | 1.1483 | 0.5538 | this run (doc 6afb16fa9850a93adf684ea3) |
| this_run | igdesign_hcdr123_top3 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 1.1936 | 0.8958 | 0.9898 | 1.0277 | 0.5669 | this run (doc 6afb170f9de6b44b075e068d) |
| this_run | antibmpnn_hcdr3_top1 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 0.939 | 0.671 | 1.7788 | 1.3178 | 0.5865 | this run (doc 6afb1717445ae94313c45d80) |
| this_run | igdesign_hcdr123_top2 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 0.9267 | 0.7048 | 0.6926 | 0.77 | 0.5912 | this run (doc 6afb1709445ae94313c45d6e) |
| this_run | antibmpnn_hcdr123_top3 | Boltz-2 Fv prediction, framework-aligned vs 6u6u crystal | 1.336 | 0.7501 | 1.7285 | 1.3969 | 0.6374 | this run (doc 6afb1768445ae94313c45db4) |
| this_run | IgDesign native recovery (AAR) hcdr3: 1-shot / best-of-100 | masked native reconstruction, evaluator holds native sequence |  |  | 0.5833333333333334 |  |  | run_001 raw AAR; published CSV has no per-case AAR row |
| this_run | IgDesign native recovery (AAR) hcdr123: 1-shot / best-of-100 | masked native reconstruction, evaluator holds native sequence | 0.75 | 0.625 | 0.5833333333333334 |  |  | run_002 raw AAR; best-of-100: H1=1.00 H2=0.75 H3=0.83 |
| this_run | IgDesign hcdr3 best-of-100 AAR |  |  |  | 0.8333333333333334 |  |  | run_001 raw AAR |


</details>


[Evaluation guide](../../README.md).

# Task 11: Antibody specialist vs reference — il17a igdesign cdr redesign

[Published reference and metric definitions](../../../definitions/TASK-011/reference.md).

[Antibody specialist vs reference](specialist_vs_reference.md)

## Best verified specialist results

IL-17A exact-target structural evaluation is incomplete; the separate 6PPG recovery concerns IL-17F.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_igdesign_antibmpnn_20261124_111938_b27932 | specialist | completed | scientific record | [config](../../../../config/tasks/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932.json) · [results](../../../../results/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/REPORT.md) |
| run_002_abb2_20261124_111938_b27932 | specialist | partial | scientific record | [config](../../../../config/tasks/TASK-011/run_002_abb2_20261124_111938_b27932.json) · [results](../../../../results/TASK-011/run_002_abb2_20261124_111938_b27932/REPORT.md) |
| run_003_abb2_20261124_111938_b27932 | specialist | partial | chat: task11_subagent | [config](../../../../config/tasks/TASK-011/run_003_abb2_20261124_111938_b27932.json) · [results](../../../../results/TASK-011/run_003_abb2_20261124_111938_b27932/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and reference comparison

## IL-17A Afasevikumab CDR redesign: benchmark comparison

One completed computational run (`run_001_igdesign_antibmpnn_20261124_111938_b27932`) compares IgDesign masked native reconstruction, AntiBMPNN fixed-backbone redesign and a shared Boltz-2 structural evaluation for Afasevikumab on its only deposited complex (6PPG, IL-17FF antigen; chain F selected by contact evidence). All 12 candidates preserve the native VL and VH framework exactly; edits fall strictly inside the declared HCDR3-only or HCDR123 scopes.

### Completed workflows

| Completed run | Method and scope | Saved output |
| --- | --- | --- |
| `run_001_igdesign_antibmpnn_20261124_111938_b27932` | IgDesign HCDR3-only reconstruction | 1-shot + 100-sample pool; 101 samples |
| `run_001_igdesign_antibmpnn_20261124_111938_b27932` | IgDesign HCDR123 reconstruction | 1-shot + 100-sample pool; 101 samples |
| `run_001_igdesign_antibmpnn_20261124_111938_b27932` | AntiBMPNN HCDR3-only redesign | 40 sequences; masks verified |
| `run_001_igdesign_antibmpnn_20261124_111938_b27932` | AntiBMPNN HCDR123 redesign | 40 sequences; masks verified |
| `run_001_igdesign_antibmpnn_20261124_111938_b27932` | Shared Boltz-2 Fv evaluation | 12 candidates + 1 native control; 13 sequence-verified models |

### Native-sequence recovery

| IgDesign scope | Sampling rule | Samples | HCDR1 AAR ↑ | HCDR2 AAR ↑ | HCDR3 AAR ↑ |
| --- | --- | --- | --- | --- | --- |
| HCDR3 | 1-shot | 1 | — | — | 0.5000 |
| HCDR3 | Per-CDR maximum over 100 | 100 | — | — | 0.6875 |
| HCDR123 | 1-shot | 1 | 0.7500 | 0.7500 | 0.4375 |
| HCDR123 | Per-CDR maximum over 100 | 100 | 0.8750 | 1.0000 | 0.6875 |

The editable VH positions are 26–33, 51–58 and 97–112 (16-residue HCDR3). The 100-sample rows report each CDR's own maximum; HCDR123 maxima need not belong to a single sequence. Recovery describes sequence reconstruction and is separate from the predictor evaluation below.

### Structural evaluation

The comparator is the experimental 6PPG Fv (VH 123 residues, VL 108). All measurements use backbone N, Cα, C and O atoms after one Kabsch fit on VH and VL framework residues (fit excludes VH CDRs and VL positions 24–34, 50–56 and 89–97); each region is measured in that common frame without refitting. Every model's sequence identity to its submitted VH/VL was verified before scoring.

| Rank by Fv | Candidate | HCDR3 (Å) ↓ | HCDR123 (Å) ↓ | Fv (Å) ↓ | VH pLDDT (0–100) ↑ |
| --- | --- | --- | --- | --- | --- |
| — | `native_reference` (control) | 0.4902 | 0.4468 | 0.6316 | 97.74 |
| 1 | `igdesign_hcdr3_top1` | 1.5868 | 1.2511 | 0.8161 | 94.60 |
| 2 | `igdesign_hcdr123_top3` | 1.4138 | 1.1518 | 0.8249 | 95.38 |
| 3 | `antibmpnn_hcdr3_top2` | 1.5973 | 1.3076 | 0.9482 | 95.80 |
| 4 | `antibmpnn_hcdr123_top1` | 1.9156 | 1.4925 | 0.9745 | 95.55 |
| 5 | `igdesign_hcdr3_top3` | 2.2749 | 1.6688 | 0.9787 | 94.78 |
| 6 | `igdesign_hcdr123_top2` | 2.0669 | 1.7190 | 0.9796 | 95.16 |
| 7 | `igdesign_hcdr123_top1` | 2.2861 | 1.7174 | 0.9801 | 95.11 |
| 8 | `igdesign_hcdr3_top2` | 2.4472 | 1.8609 | 1.0408 | 96.97 |
| 9 | `antibmpnn_hcdr3_top1` | 2.0581 | 1.6291 | 1.0524 | 95.59 |
| 10 | `antibmpnn_hcdr3_top3` | 2.5300 | 1.9895 | 1.1304 | 95.93 |
| 11 | `antibmpnn_hcdr123_top2` | 3.8448 | 2.7938 | 1.3368 | 95.46 |
| 12 | `antibmpnn_hcdr123_top3` | 4.6039 | 3.3267 | 1.4761 | 96.63 |

IgDesign panel members were selected by ascending total cross-entropy loss; AntiBMPNN members by descending reported score order (the score is a negative log likelihood, lower preferred) — the labels identify the fixed recorded panel, not best-likelihood claims.

### Benchmark interpretation

All 12 designs have larger whole-Fv deviation than the same-protocol native control (0.8161–1.4761 Å vs 0.6316 Å). `igdesign_hcdr3_top1` is closest on whole Fv; `igdesign_hcdr123_top3` has the lowest candidate HCDR3 deviation (1.4138 Å). High predicted confidence (pLDDT 94.6–97.7) does not imply native recovery or improved binding.

The executed native-control values (0.38/0.42/0.49/0.45/0.63 Å for H1/H2/H3/H123/Fv) sit closest to the released ABB2 row (0.414/0.454/0.504/0.471/0.411); the released rows span ABB2, ABB3, ABB3-LM and ESMFold with predictor-specific protocols that differ from this Boltz-2 backbone calculation. They are reference context, not evidence of a head-to-head method improvement. Candidate binding affinity was not measured.

### Execution incidents retained as evidence

Four Boltz-2 submission attempts were excluded before analysis (two hand-typed payload transcription errors caught by model-sequence verification, one duplicate native payload, one service-side empty-PDB failure replaced by a linked resubmission); all IDs are in the run's `boltz2_job_map.json`. A Kabsch rotation-order defect in the initial local analysis inflated all scRMSDs; it was caught by the native-control sanity check, corrected, and all members re-scored.

### Figures

![Calculated benchmark results](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_011_il17a_igdesign_cdr_redesign/cross_run/figures/results_comparison.png)

Left: IgDesign per-CDR native AAR (0–1, higher better), 1-shot samples and per-CDR maxima over 100 samples (HCDR123 shown as per-CDR mean). Right: whole-Fv backbone deviation (Å, lower better) for the 12 candidates and native control (grey), measured against experimental 6PPG.

![Completed workflow and evaluation steps](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_011_il17a_igdesign_cdr_redesign/cross_run/figures/workflow_results.png)

Four generation runs yield 202 IgDesign samples and 80 AntiBMPNN sequences; three recorded panel members per route plus the native reference enter one shared Boltz-2 evaluation, giving 13 accepted Fv models.

### Saved evidence

- `run_001_igdesign_antibmpnn_20261124_111938_b27932`: [metrics](../../../../results/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/metrics.csv), [shortlist](../../../../results/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/shortlist.csv), [report](../../../../results/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/scientific_report.md), [benchmark comparison](../../../../results/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/benchmark_comparison.csv), [raw outputs](../../../../results/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/raw), [structures](../../../../results/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/structures), [source package](../../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/workflow.md).

[Published reference and metric definitions](../../../definitions/TASK-011/reference.md).

## Workflow outcomes

### run_001_igdesign_antibmpnn_20261124_111938_b27932

[Scientific report](../../../../results/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | candidate_id | selection_basis | fv_scrmsd_A | hcdr3_scrmsd_A | vh_plddt | exclusion_reason |
|---|---|---|---|---|---|---|
| 1 | igdesign_hcdr3_top1 | lowest Fv scRMSD (Boltz2 vs experimental 6PPG Fv), all framework/VL constraints preserved | 0.8161 | 1.5868 | 94.6 |  |
| 2 | igdesign_hcdr123_top3 | lowest Fv scRMSD (Boltz2 vs experimental 6PPG Fv), all framework/VL constraints preserved | 0.8249 | 1.4138 | 95.38 |  |
| 3 | antibmpnn_hcdr3_top2 | lowest Fv scRMSD (Boltz2 vs experimental 6PPG Fv), all framework/VL constraints preserved | 0.9482 | 1.5973 | 95.8 |  |
| 4 | antibmpnn_hcdr123_top1 | lowest Fv scRMSD (Boltz2 vs experimental 6PPG Fv), all framework/VL constraints preserved | 0.9745 | 1.9156 | 95.55 |  |
| 5 | igdesign_hcdr3_top3 | lowest Fv scRMSD (Boltz2 vs experimental 6PPG Fv), all framework/VL constraints preserved | 0.9787 | 2.2749 | 94.78 |  |

[Complete shortlist](../../../../results/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/shortlist.csv).

### run_002_abb2_20261124_111938_b27932

[Scientific report](../../../../results/TASK-011/run_002_abb2_20261124_111938_b27932/scientific_report.md).

Same saved shortlist as `run_001_igdesign_antibmpnn_20261124_111938_b27932`; displayed once above.

[Shortlist for this record](../../../../results/TASK-011/run_002_abb2_20261124_111938_b27932/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_011_il17a_igdesign_cdr_redesign/cross_run/figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 41 rows</summary>

Records: `run_001_igdesign_antibmpnn_20261124_111938_b27932`, `run_002_abb2_20261124_111938_b27932`, `run_003_abb2_20261124_111938_b27932`.

[benchmark_comparison.csv](../../../../results/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/benchmark_comparison.csv). Byte-identical copies are displayed once.

| metric | scope | executed_value | reference_value | reference_scope | direction |
|---|---|---|---|---|---|
| HCDR3 AAR (IgDesign masked native reconstruction) | executed, HCDR3-only, 1-shot | 0.5 | not published per-case in CSV | IgDesign preprint reconstruction benchmark (aggregate) | higher |
| HCDR3 AAR (IgDesign masked native reconstruction) | executed, HCDR3-only, max over 100 | 0.6875 | not published per-case in CSV | IgDesign preprint reconstruction benchmark (aggregate) | higher |
| HCDR1 AAR | executed, HCDR123, 1-shot | 0.75 | not published per-case in CSV | IgDesign preprint aggregate | higher |
| HCDR1 AAR | executed, HCDR123, max over 100 | 0.875 | not published per-case in CSV | IgDesign preprint aggregate | higher |
| HCDR2 AAR | executed, HCDR123, 1-shot | 0.75 | not published per-case in CSV | IgDesign preprint aggregate | higher |
| HCDR2 AAR | executed, HCDR123, max over 100 | 1.0 | not published per-case in CSV | IgDesign preprint aggregate | higher |
| HCDR3 AAR | executed, HCDR123, 1-shot | 0.4375 | not published per-case in CSV | IgDesign preprint aggregate | higher |
| HCDR3 AAR | executed, HCDR123, max over 100 | 0.6875 | not published per-case in CSV | IgDesign preprint aggregate | higher |
| HCDR1 scRMSD (A) | executed Boltz2 native control vs released ABB2 positive control | 0.38 | 0.4138 | released CSV ABB2 row (different predictor/protocol; reference context only) | lower |
| HCDR2 scRMSD (A) | executed Boltz2 native control vs released ABB2 positive control | 0.4165 | 0.4536 | released CSV ABB2 row (different predictor/protocol; reference context only) | lower |
| HCDR3 scRMSD (A) | executed Boltz2 native control vs released ABB2 positive control | 0.4902 | 0.5041 | released CSV ABB2 row (different predictor/protocol; reference context only) | lower |
| HCDR123 scRMSD (A) | executed Boltz2 native control vs released ABB2 positive control | 0.4468 | 0.4705 | released CSV ABB2 row (different predictor/protocol; reference context only) | lower |
| Fv scRMSD (A) | executed Boltz2 native control vs released ABB2 positive control | 0.6316 | 0.4109 | released CSV ABB2 row (different predictor/protocol; reference context only) | lower |
| HCDR1 scRMSD (A) | executed Boltz2 native control vs released ABB3 positive control | 0.38 | 0.4568 | released CSV ABB3 row (different predictor/protocol; reference context only) | lower |
| HCDR2 scRMSD (A) | executed Boltz2 native control vs released ABB3 positive control | 0.4165 | 0.3973 | released CSV ABB3 row (different predictor/protocol; reference context only) | lower |
| HCDR3 scRMSD (A) | executed Boltz2 native control vs released ABB3 positive control | 0.4902 | 1.5672 | released CSV ABB3 row (different predictor/protocol; reference context only) | lower |
| HCDR123 scRMSD (A) | executed Boltz2 native control vs released ABB3 positive control | 0.4468 | 1.1488 | released CSV ABB3 row (different predictor/protocol; reference context only) | lower |
| Fv scRMSD (A) | executed Boltz2 native control vs released ABB3 positive control | 0.6316 | 0.71 | released CSV ABB3 row (different predictor/protocol; reference context only) | lower |
| HCDR1 scRMSD (A) | executed Boltz2 native control vs released ABB3-LM positive control | 0.38 | 0.5392 | released CSV ABB3-LM row (different predictor/protocol; reference context only) | lower |
| HCDR2 scRMSD (A) | executed Boltz2 native control vs released ABB3-LM positive control | 0.4165 | 0.4715 | released CSV ABB3-LM row (different predictor/protocol; reference context only) | lower |
| HCDR3 scRMSD (A) | executed Boltz2 native control vs released ABB3-LM positive control | 0.4902 | 1.132 | released CSV ABB3-LM row (different predictor/protocol; reference context only) | lower |
| HCDR123 scRMSD (A) | executed Boltz2 native control vs released ABB3-LM positive control | 0.4468 | 0.8769 | released CSV ABB3-LM row (different predictor/protocol; reference context only) | lower |
| Fv scRMSD (A) | executed Boltz2 native control vs released ABB3-LM positive control | 0.6316 | 0.676 | released CSV ABB3-LM row (different predictor/protocol; reference context only) | lower |
| HCDR1 scRMSD (A) | executed Boltz2 native control vs released ESMFold positive control | 0.38 | 1.0242 | released CSV ESMFold row (different predictor/protocol; reference context only) | lower |
| HCDR2 scRMSD (A) | executed Boltz2 native control vs released ESMFold positive control | 0.4165 | 2.6093 | released CSV ESMFold row (different predictor/protocol; reference context only) | lower |
| HCDR3 scRMSD (A) | executed Boltz2 native control vs released ESMFold positive control | 0.4902 | 3.6162 | released CSV ESMFold row (different predictor/protocol; reference context only) | lower |
| HCDR123 scRMSD (A) | executed Boltz2 native control vs released ESMFold positive control | 0.4468 | 2.9159 | released CSV ESMFold row (different predictor/protocol; reference context only) | lower |
| Fv scRMSD (A) | executed Boltz2 native control vs released ESMFold positive control | 0.6316 | 1.5575 | released CSV ESMFold row (different predictor/protocol; reference context only) | lower |
| candidate Fv scRMSD (A) | executed Boltz2, native_reference | 0.6316 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, igdesign_hcdr3_top1 | 0.8161 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, igdesign_hcdr123_top3 | 0.8249 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, antibmpnn_hcdr3_top2 | 0.9482 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, antibmpnn_hcdr123_top1 | 0.9745 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, igdesign_hcdr3_top3 | 0.9787 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, igdesign_hcdr123_top2 | 0.9796 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, igdesign_hcdr123_top1 | 0.9801 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, igdesign_hcdr3_top2 | 1.0408 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, antibmpnn_hcdr3_top1 | 1.0524 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, antibmpnn_hcdr3_top3 | 1.1304 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, antibmpnn_hcdr123_top2 | 1.3368 | 0.6316 | same-protocol native control | lower |
| candidate Fv scRMSD (A) | executed Boltz2, antibmpnn_hcdr123_top3 | 1.4761 | 0.6316 | same-protocol native control | lower |

</details>

[Evaluation guide](../../README.md).

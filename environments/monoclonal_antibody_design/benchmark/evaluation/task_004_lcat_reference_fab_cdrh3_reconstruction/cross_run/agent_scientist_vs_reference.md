# Task 4: Agent Scientist vs reference — lcat reference fab cdrh3 reconstruction

Task **4** · 5 Agent Scientist and 4 specialist scientific records · 5 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_004_lcat_reference_fab_cdrh3_reconstruction/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_abflow_h3_reconstruction | Agent Scientist | completed | scientific record | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_001_abflow_h3_reconstruction/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_001_abflow_h3_reconstruction.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_001_abflow_h3_reconstruction/REPORT.md) |
| run_002_diffab_local | Agent Scientist | completed | scientific record | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_002_diffab_local/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_002_diffab_local.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_002_diffab_local/REPORT.md) |
| run_003_antibmpnn_native_backbone | Agent Scientist | completed | scientific record | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_003_antibmpnn_native_backbone/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_003_antibmpnn_native_backbone.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_003_antibmpnn_native_backbone/REPORT.md) |
| run_004_abflow_multi_cdr | Agent Scientist | completed | scientific record | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_004_abflow_multi_cdr/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_004_abflow_multi_cdr.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_004_abflow_multi_cdr/REPORT.md) |
| run_005_epitope_abgen_antibmpnn_h3 | Agent Scientist | partial | scientific record | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_005_epitope_abgen_antibmpnn_h3/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_005_epitope_abgen_antibmpnn_h3.json) |
| run_011_abflow_diffab_benchmark_normal_20261110 | Agent Scientist | partial | chat: task4 | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_011_abflow_diffab_benchmark_normal_20261110/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_011_abflow_diffab_benchmark_normal_20261110.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_011_abflow_diffab_benchmark_normal_20261110/REPORT.md) |
| run_012_abflow_diffab_refinement_normal_20261114 | Agent Scientist | partial | chat: task4_1 | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_012_abflow_diffab_refinement_normal_20261114/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_012_abflow_diffab_refinement_normal_20261114.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_012_abflow_diffab_refinement_normal_20261114/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## LCAT / 5BV7 — multi-workflow benchmark comparison


Four completed tracks assess the same 5BV7 reconstruction case under distinct conditioning: pose-blind AbFlow, pose-conditioned DiffAb, fixed native-backbone AntiBMPNN, and multi-CDR AbFlow. **Bold values are numerically favorable to the published aggregate in that metric**, with the sample and conditioning stated in every table. The published Tables 1–2 summarize 60 complexes.

### Completed workflows

| Run | Conditioning | Evaluation scope |
| --- | --- | --- |
| run_001_abflow_h3_reconstruction | Pose-blind H3 | 1-shot + separate 32-sample pool |
| run_002_diffab_local | Pose-conditioned H3 | 32 samples |
| run_003_antibmpnn_native_backbone | Fixed native backbone | 32 sequence samples |
| run_004_abflow_multi_cdr | Separate multi-CDR track | 1 sample |

### Table 1 sequence recovery

| Track | Sample scope | AAR ↑ | CAAR ↑ |
| --- | --- | --- | --- |
| Published 60-case mean | Aggregate | 0.4234 | 0.2824 |
| AbFlow 1-shot | n=1 | **0.5263** | **0.3333** |
| AbFlow pool | n=32 | **0.5263** | **0.3333** |
| DiffAb pose-conditioned | n=32 | 0.2747 | 0.1458 |
| AntiBMPNN native backbone | n=32 | **0.5526** | **0.3542** |

### Table 1 structural measurements

| Track | TM-score ↑ | lDDT ↑ | H3 in-place Cα RMSD Å ↓ | DockQ ↑ |
| --- | --- | --- | --- | --- |
| Published 60-case mean | 0.9736 | 0.8522 | 8.2500 | 0.4230 |
| AbFlow 1-shot | 0.9648 | 0.8105 | 14.4720 | **0.8890** |
| AbFlow pool | 0.9653 | 0.8104 | 14.5787 | **0.8611** |
| DiffAb pose-conditioned | **0.9785** | **0.8956** | **4.5504** | **0.5877** |

DockQ uses the saved H3-only evaluator. H3 placement RMSD is the in-place Appendix C measurement, while the multi-CDR table below uses per-CDR Kabsch alignment. The fixed-backbone track is interpreted through sequence recovery because its coordinates are supplied as input.

### Table 2 multi-CDR reconstruction — run_004

| CDR Kabsch Cα RMSD (Å) ↓ | Published mean | 5BV7 result | Result − mean |
| --- | --- | --- | --- |
| H1 Kabsch | 0.6300 | **0.6063** | -0.0237 |
| H2 Kabsch | 0.5500 | **0.5307** | -0.0193 |
| H3 Kabsch | 1.8300 | 2.6302 | +0.8002 |
| L1 Kabsch | 0.6400 | 0.7824 | +0.1424 |
| L2 Kabsch | 0.2500 | **0.1248** | -0.1252 |
| L3 Kabsch | 0.6500 | 2.0849 | +1.4349 |

| Whole-structure endpoint | Published mean | 5BV7 result |
| --- | --- | --- |
| TM-score ↑ | .9707 | 0.9593 |
| lDDT ↑ | .8151 | 0.7686 |
| DockQ ↑ | .431 | 0.3450 |

### Best observed samples within each track

These highlights are retrospective score extrema. The saved frozen sampling/ranking orders remain the selection records.

| Track | Candidate(s) | Criterion | Value | Selection context |
| --- | --- | --- | --- | --- |
| AbFlow pool | 5bv7_h3_005 | DockQ | 0.8900 | Observed after evaluation |
| DiffAb pose-conditioned | 5bv7_diffab_g012 | RMSD(CA) CDRH3 | 2.7666 | Observed after evaluation |
| Native-backbone sequence recovery | 5bv7_abmpnn_023, 5bv7_abmpnn_007, 5bv7_abmpnn_005, 5bv7_abmpnn_018, 5bv7_abmpnn_028, 5bv7_abmpnn_025, 5bv7_abmpnn_027, 5bv7_abmpnn_020 | AAR H3 | 0.6316 | Observed after evaluation |

### Benchmark interpretation

The pose-blind AbFlow 1-shot has AAR **0.5263**, CAAR **0.3333** and DockQ **0.889**, above published aggregate means of 0.4234, 0.2824 and 0.423. Its H3 placement RMSD is **14.4720 Å**, versus the aggregate 8.25 Å. The 32-sample AbFlow pool has mean DockQ **0.8611**; the pose-conditioned DiffAb track has mean H3 RMSD **4.5504 Å**. These single-case results describe complementary sequence, placement and docking outcomes under the declared input conditions.

The native-backbone track has mean AAR **0.5526** and CAAR **0.3542**, evaluated as sequence recovery with supplied geometry. The multi-CDR result has lower H1, H2 and L2 Kabsch RMSDs than the published means, and higher H3, L1 and L3 RMSDs. Numerical highlights summarize this 5BV7 case; dataset-level method performance retains the 60-case scope of the published reference.

### Results figures

![Calculated candidate and workflow comparison](figures/results_comparison.png)

**Results chart.** The bars summarize the 5BV7 H3 tracks, with dashed lines showing the published 60-complex means. Sequence recovery and structural endpoints occupy separate panels. The orange sequence-recovery track receives the native backbone; conditioning and sample scope remain explicit.

![Executed workflow steps](figures/workflow_results.png)

**Workflow diagram.** Each lane retains its own input conditioning, sample scope, frozen ordering and evaluator. Pose-blind H3 reconstruction, pose-conditioned generation, fixed-backbone sequence design and multi-CDR reconstruction are shown as distinct tracks.

### Saved evidence

[run_001_abflow_h3_reconstruction: metrics](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_001_abflow_h3_reconstruction/metrics.csv) · [run_001_abflow_h3_reconstruction: shortlist](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_001_abflow_h3_reconstruction/shortlist.csv) · [run_001_abflow_h3_reconstruction: report](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_001_abflow_h3_reconstruction/scientific_report.md) · [run_002_diffab_local: metrics](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_002_diffab_local/metrics.csv) · [run_002_diffab_local: shortlist](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_002_diffab_local/shortlist.csv) · [run_002_diffab_local: report](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_002_diffab_local/scientific_report.md) · [run_003_antibmpnn_native_backbone: metrics](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_003_antibmpnn_native_backbone/metrics.csv) · [run_003_antibmpnn_native_backbone: shortlist](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_003_antibmpnn_native_backbone/shortlist.csv) · [run_003_antibmpnn_native_backbone: report](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_003_antibmpnn_native_backbone/scientific_report.md) · [run_004_abflow_multi_cdr: metrics](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_004_abflow_multi_cdr/metrics.csv) · [run_004_abflow_multi_cdr: shortlist](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_004_abflow_multi_cdr/shortlist.csv) · [run_004_abflow_multi_cdr: report](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_004_abflow_multi_cdr/scientific_report.md). [Published reference](../../../definitions/task_004_lcat_reference_fab_cdrh3_reconstruction/reference.md).

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 6 rows</summary>


Records: `run_001_abflow_h3_reconstruction`.


[benchmark_comparison.csv](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_001_abflow_h3_reconstruction/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | this_run_5bv7_1shot | published_aggregate_mean | published_aggregate_sd | published_table | n_cases | comparability | verdict |
|---|---|---|---|---|---|---|---|
| AAR H3 | 0.5263 | 0.4234 | 0.1334 | Table 1 | 60 | same evaluator/protocol (single case vs aggregate) | within spread (z=+0.77) |
| CAAR H3 | 0.3333 | 0.2824 | 0.2037 | Table 1 | 60 | same | within spread (z=+0.25) |
| TMscore | 0.9648 | 0.9736 | 0.009 | Table 1 | 60 | same | within spread (z=-0.98) |
| LDDT | 0.8105 | 0.8522 | 0.0216 | Table 1 | 60 | same | below mean (z=-1.93) |
| RMSD AppC H3 | 14.472 | 8.25 | 4.55 | Table 1 | 60 | same definition (Appendix C) | above mean (z=+1.37), heavy-tailed metric |
| DockQ cdrh3_only | 0.889 | 0.423 | 0.161 | Table 1 | 60 | same | above mean (z=+2.89); widest-variance published metric |


</details>

<details>
<summary>Table 2: scientific table — 6 rows</summary>


Records: `run_002_diffab_local`.


[benchmark_comparison.csv](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_002_diffab_local/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | this_run_5bv7_diffab_n32_mean | published_aggregate_mean | published_aggregate_sd | published_table | n_cases | comparability | verdict |
|---|---|---|---|---|---|---|---|
| AAR H3 | 0.2747 | 0.4234 | 0.1334 | Table 1 | 60 | protocol-different (in-context vs pose-blind); evaluator identical | below reference (comparator only) |
| CAAR H3 | 0.1458 | 0.2824 | 0.2037 | Table 1 | 60 | same | below reference (comparator only) |
| TMscore | 0.9785 | 0.9736 | 0.009 | Table 1 | 60 | same | matches (conditioned on native framework) |
| LDDT | 0.8956 | 0.8522 | 0.0216 | Table 1 | 60 | same | above reference |
| RMSD H3 in-place | 4.5504 | 8.25 | 4.55 | Table 1 | 60 | same | above mean (z=+1.7 vs aggregate; pose-conditioned) |
| DockQ | 0.5877 | 0.423 | 0.161 | Table 1 | 60 | same | above reference |


</details>

<details>
<summary>Table 3: scientific table — 5 rows</summary>


Records: `run_003_antibmpnn_native_backbone`.


[benchmark_comparison.csv](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_003_antibmpnn_native_backbone/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | this_run_5bv7_antibmpnn_n32_mean | published_aggregate_mean | published_aggregate_sd | published_table | n_cases | comparability | verdict |
|---|---|---|---|---|---|---|---|
| AAR H3 | 0.5526 | 0.4234 | 0.1334 | Table 1 | 60 | isolation-relaxed declared variant (native backbone supplied); evaluator identical | above reference — not comparable 1:1 (less blind) |
| CAAR H3 | 0.3542 | 0.2824 | 0.2037 | Table 1 | 60 | same | above reference — not comparable 1:1 |
| RMSD H3 | 0.0 | 8.25 | 4.55 | Table 1 | 60 | by construction (fixed backbone) | not_comparable |
| TMscore | 1.0 | 0.9736 | 0.009 | Table 1 | 60 | by construction | not_comparable |
| DockQ | artifact | 0.423 | 0.161 | Table 1 | 60 | evaluator reduction artifact on identical backbones | not_comparable |


</details>

<details>
<summary>Table 4: scientific table — 10 rows</summary>


Records: `run_004_abflow_multi_cdr`.


[benchmark_comparison.csv](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_004_abflow_multi_cdr/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | this_run_5bv7 | published_aggregate | published_table | n_cases | comparability | verdict |
|---|---|---|---|---|---|---|
| RMSD(CA) CDRH1 Kabsch | 0.6063 | 0.63 | Table 2 multi-CDR | 60 | same evaluator, same Kabsch CDR RMSD definition; single case vs aggregate | matches (0.96x published) |
| RMSD(CA) CDRH2 Kabsch | 0.5307 | 0.55 | Table 2 multi-CDR | 60 | same | matches (0.96x published) |
| RMSD(CA) CDRH3 Kabsch | 2.6302 | 1.83 | Table 2 multi-CDR | 60 | same | above (1.44x published) |
| RMSD(CA) CDRL1 Kabsch | 0.7824 | 0.64 | Table 2 multi-CDR | 60 | same | slightly above (1.22x) |
| RMSD(CA) CDRL2 Kabsch | 0.1248 | 0.25 | Table 2 multi-CDR | 60 | same | below (0.50x published) |
| RMSD(CA) CDRL3 Kabsch | 2.0849 | 0.65 | Table 2 multi-CDR | 60 | same | above (3.21x published) — single-case outlier |
| AAR H3 | 0.4211 | 0.4352 | Table 2 multi-CDR (paper panel) | 60 | paper-panel value, not in repo benchmark md | within spread |
| TMscore | 0.9593 | 0.9707 | Table 2 full-atom | 60 | same evaluator | slightly below |
| LDDT | 0.7686 | 0.8151 | Table 2 full-atom | 60 | same | below |
| DockQ cdrh3_only | 0.345 | 0.431 | Table 2 full-atom | 60 | same | below |


</details>


[Evaluation guide](../../README.md).

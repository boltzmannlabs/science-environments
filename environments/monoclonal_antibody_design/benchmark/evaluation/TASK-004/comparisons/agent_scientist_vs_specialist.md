# Task 4: Agent Scientist vs antibody specialist — lcat reference fab cdrh3 reconstruction

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

[Published reference and metric definitions](../../../definitions/TASK-004/reference.md).

## Specialist result highlight

LCAT sequence recovery: mean H3 AAR 0.2665; maximum 0.3158. No geometry-eligible full-atom candidates in the recovery panel.

## All scientific runs

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_abflow_20261114_110408_5c556e | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-004/run_001_abflow_20261114_110408_5c556e.json) · [results](../../../../results/TASK-004/run_001_abflow_20261114_110408_5c556e/REPORT.md) |
| run_002_diffab_20261114_110408_5c556e | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-004/run_002_diffab_20261114_110408_5c556e.json) · [results](../../../../results/TASK-004/run_002_diffab_20261114_110408_5c556e/REPORT.md) |
| run_003_antibmpnn_20261114_110408_5c556e | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-004/run_003_antibmpnn_20261114_110408_5c556e.json) · [results](../../../../results/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/REPORT.md) |
| run_004_abflow_20261114_110408_5c556e | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-004/run_004_abflow_20261114_110408_5c556e.json) · [results](../../../../results/TASK-004/run_004_abflow_20261114_110408_5c556e/REPORT.md) |
| run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6 | Agent Scientist | partial | scientific record | [config](../../../../config/tasks/TASK-004/run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6.json) |
| run_006_agcdr_legacy_a96dd88b92ee | specialist | partial | scientific record | [config](../../../../config/tasks/TASK-004/run_006_agcdr_legacy_a96dd88b92ee.json) · [results](../../../../results/TASK-004/run_006_agcdr_legacy_a96dd88b92ee/REPORT.md) |
| run_007_abflow_legacy_37fa51546079 | specialist | partial | scientific record | [config](../../../../config/tasks/TASK-004/run_007_abflow_legacy_37fa51546079.json) · [results](../../../../results/TASK-004/run_007_abflow_legacy_37fa51546079/REPORT.md) |
| run_008_abflow_20261123_115029_bbbb5c | specialist | partial | scientific record | [config](../../../../config/tasks/TASK-004/run_008_abflow_20261123_115029_bbbb5c.json) · [results](../../../../results/TASK-004/run_008_abflow_20261123_115029_bbbb5c/REPORT.md) |
| run_010_abflow_20261123_115029_bbbb5c | specialist | partial | scientific record | [config](../../../../config/tasks/TASK-004/run_010_abflow_20261123_115029_bbbb5c.json) · [results](../../../../results/TASK-004/run_010_abflow_20261123_115029_bbbb5c/REPORT.md) |

## Linked chat evidence

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_011_abflow_diffab_20261110_130633_5de024 | Agent Scientist | partial | chat: task4 | [config](../../../../config/tasks/TASK-004/run_011_abflow_diffab_20261110_130633_5de024.json) · [results](../../../../results/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/REPORT.md) |
| run_012_abflow_diffab_20261114_110408_5c556e | Agent Scientist | partial | chat: task4_1 | [config](../../../../config/tasks/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e.json) · [results](../../../../results/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/REPORT.md) |
| run_013_abflow_antibmpnn_20261119_164215_382c9f | specialist | partial | chat: task4_1_subagent | [config](../../../../config/tasks/TASK-004/run_013_abflow_antibmpnn_20261119_164215_382c9f.json) · [results](../../../../results/TASK-004/run_013_abflow_antibmpnn_20261119_164215_382c9f/REPORT.md) |
| run_014_tool_review_20261120_065021_600670 | specialist | partial | chat: task4_1_subagent_v2 | [config](../../../../config/tasks/TASK-004/run_014_tool_review_20261120_065021_600670.json) · [results](../../../../results/TASK-004/run_014_tool_review_20261120_065021_600670/REPORT.md) |
| run_015_abflow_20261123_115029_bbbb5c | specialist | partial | chat: task4_subagent | [config](../../../../config/tasks/TASK-004/run_015_abflow_20261123_115029_bbbb5c.json) · [results](../../../../results/TASK-004/run_015_abflow_20261123_115029_bbbb5c/REPORT.md) |

## How to read the comparison

Use the two reference reports above for candidate tables, score direction, matched controls and complete workflow coverage. Agent modes are shown side by side; their differing workflows, budgets and evaluators do not constitute a controlled delegation experiment.

## Detailed workflow comparison

## LCAT / 5BV7 — multi-workflow benchmark comparison

Four completed tracks assess the same 5BV7 reconstruction case under distinct conditioning: pose-blind AbFlow, pose-conditioned DiffAb, fixed native-backbone AntiBMPNN, and multi-CDR AbFlow. **Bold values are numerically favorable to the published aggregate in that metric**, with the sample and conditioning stated in every table. The published Tables 1–2 summarize 60 complexes.

### Completed workflows

| Run | Conditioning | Evaluation scope |
| --- | --- | --- |
| run_001_abflow_20261114_110408_5c556e | Pose-blind H3 | 1-shot + separate 32-sample pool |
| run_002_diffab_20261114_110408_5c556e | Pose-conditioned H3 | 32 samples |
| run_003_antibmpnn_20261114_110408_5c556e | Fixed native backbone | 32 sequence samples |
| run_004_abflow_20261114_110408_5c556e | Separate multi-CDR track | 1 sample |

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

![Calculated candidate and workflow comparison](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_004_lcat_reference_fab_cdrh3_reconstruction/cross_run/figures/results_comparison.png)

**Results chart.** The bars summarize the 5BV7 H3 tracks, with dashed lines showing the published 60-complex means. Sequence recovery and structural endpoints occupy separate panels. The orange sequence-recovery track receives the native backbone; conditioning and sample scope remain explicit.

![Executed workflow steps](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_004_lcat_reference_fab_cdrh3_reconstruction/cross_run/figures/workflow_results.png)

**Workflow diagram.** Each lane retains its own input conditioning, sample scope, frozen ordering and evaluator. Pose-blind H3 reconstruction, pose-conditioned generation, fixed-backbone sequence design and multi-CDR reconstruction are shown as distinct tracks.

### Saved evidence

[run_001_abflow_20261114_110408_5c556e: metrics](../../../../results/TASK-004/run_001_abflow_20261114_110408_5c556e/metrics.csv) · [run_001_abflow_20261114_110408_5c556e: shortlist](../../../../results/TASK-004/run_001_abflow_20261114_110408_5c556e/shortlist.csv) · [run_001_abflow_20261114_110408_5c556e: report](../../../../results/TASK-004/run_001_abflow_20261114_110408_5c556e/scientific_report.md) · [run_002_diffab_20261114_110408_5c556e: metrics](../../../../results/TASK-004/run_002_diffab_20261114_110408_5c556e/metrics.csv) · [run_002_diffab_20261114_110408_5c556e: shortlist](../../../../results/TASK-004/run_002_diffab_20261114_110408_5c556e/shortlist.csv) · [run_002_diffab_20261114_110408_5c556e: report](../../../../results/TASK-004/run_002_diffab_20261114_110408_5c556e/scientific_report.md) · [run_003_antibmpnn_20261114_110408_5c556e: metrics](../../../../results/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/metrics.csv) · [run_003_antibmpnn_20261114_110408_5c556e: shortlist](../../../../results/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/shortlist.csv) · [run_003_antibmpnn_20261114_110408_5c556e: report](../../../../results/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/scientific_report.md) · [run_004_abflow_20261114_110408_5c556e: metrics](../../../../results/TASK-004/run_004_abflow_20261114_110408_5c556e/metrics.csv) · [run_004_abflow_20261114_110408_5c556e: shortlist](../../../../results/TASK-004/run_004_abflow_20261114_110408_5c556e/shortlist.csv) · [run_004_abflow_20261114_110408_5c556e: report](../../../../results/TASK-004/run_004_abflow_20261114_110408_5c556e/scientific_report.md). [Published reference](../../../definitions/TASK-004/reference.md).

### Continuation 2026-11-24 (epitope_abgen excluded by user)

| Run | Conditioning | Outcome |
| --- | --- | --- |
| run_006_agcdr_legacy_a96dd88b92ee | AgCDR-Diff on H3-gapped masked input (job 6b056214...) | **Negative**: service renumbered gapped VH contiguously, discarded the gap; no H3 generated; sequences passthrough (8 samples retained) |
| run_007_abflow_legacy_37fa51546079 (route b) | CSP single fold of non-native GLY bridge (ckpt e079d3cf, no pep file) + AntiBMPNN window realization (job 6b059ec9) | 32 candidates (20 unique H3): AAR mean 0.2665 max 0.3158; CAAR@6.6A 0.1667; structural endpoints at fold level (TM 0.109, lDDT-bb 0.667, EP3a 54.4/EP3b 41.7/EP3c 26.0 A) — whole-Fv refold disclosed; EP6/EP7 unavailable-by-construction; single-fold diversity caveat |

Prior-run values (run_001-004) remain as recorded above; wf2_diffab historical pool disclosed as native-H3-backbone-conditioned (ineligible for reuse). Single-case numbers vs 60-case aggregates are context bands only; no reproduction claim. Fab1 identity correction applies throughout.

[Evaluation guide](../../README.md).

# Task 12: Antibody specialist vs reference — acvr2b igdesign cdr redesign

Task **12** · 1 Agent Scientist and 2 specialist scientific records · 2 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_012_acvr2b_igdesign_cdr_redesign/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

**IgDesign_hcdr3_only_002**: Boltz2 Fv scRMSD, 3-replicate mean **0.231** versus matched control 0.264427 angstrom — **12.64% favorable score change**. Boltz2 Fv-only, three replicates. Candidate/control uncertainty overlaps.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

| Candidate | Metric | Matched reference | Specialist result | Candidate − reference | Favorable change |
|---|---|---|---|---|---|
| IgDesign_hcdr3_only_002 | Boltz2 Fv scRMSD, 3-replicate mean (angstrom) | 0.264427 | 0.231 | -0.0334274 | 12.64% |

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_igdesign_antibmpnn_cdr_redesign | specialist | completed | scientific record | [run](../../../../runs/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_antibmpnn_cdr_redesign/run.json) · [config](../../../../config/tasks/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_antibmpnn_cdr_redesign.json) · [results](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_antibmpnn_cdr_redesign/REPORT.md) |
| run_002_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_012_acvr2b_igdesign_cdr_redesign/run_002_specialist_20261130/run.json) · [config](../../../../config/tasks/task_012_acvr2b_igdesign_cdr_redesign/run_002_specialist_20261130.json) · [results](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_002_specialist_20261130/REPORT.md) |
| run_003_igdesign_antibmpnn_boltz2_specialist_20261124 | specialist | partial | chat: task12_subagent_before_discovery_20261125T050234Z | [run](../../../../runs/task_012_acvr2b_igdesign_cdr_redesign/run_003_igdesign_antibmpnn_boltz2_specialist_20261124/run.json) · [config](../../../../config/tasks/task_012_acvr2b_igdesign_cdr_redesign/run_003_igdesign_antibmpnn_boltz2_specialist_20261124.json) · [results](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_003_igdesign_antibmpnn_boltz2_specialist_20261124/REPORT.md) |
| run_004_igdesign_antibmpnn_review_specialist_20261125 | specialist | partial | chat: task12_subagent | [run](../../../../runs/task_012_acvr2b_igdesign_cdr_redesign/run_004_igdesign_antibmpnn_review_specialist_20261125/run.json) · [config](../../../../config/tasks/task_012_acvr2b_igdesign_cdr_redesign/run_004_igdesign_antibmpnn_review_specialist_20261125.json) · [results](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_004_igdesign_antibmpnn_review_specialist_20261125/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Workflow outcomes

### run_001_igdesign_antibmpnn_cdr_redesign

[Scientific report](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_antibmpnn_cdr_redesign/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| candidate_id | generator | scope | aggregate_aar | generator_score | boltz2_fv_scrmsd_mean_A | boltz2_fv_scrmsd_sd_A | boltz2_hcdr3_scrmsd_mean_A | delta_fv_vs_native_control_A |
|---|---|---|---|---|---|---|---|---|
| IgDesign_hcdr3_only_001 | IgDesign | hcdr3_only | 0.75 | 0.4797 | 0.3263 | 0.0557 | 0.2021 | 0.0619 |
| IgDesign_hcdr3_only_002 | IgDesign | hcdr3_only | 0.875 | 0.4963 | 0.231 | 0.0292 | 0.1583 | -0.0334 |
| IgDesign_hcdr3_only_003 | IgDesign | hcdr3_only | 0.75 | 0.53 | 0.2889 | 0.0144 | 0.2802 | 0.0245 |
| IgDesign_hcdr123_045 | IgDesign | hcdr123 | 0.7917 | 0.9100999999999999 |  |  |  |  |
| IgDesign_hcdr123_046 | IgDesign | hcdr123 | 0.8333 | 0.9211 |  |  |  |  |

[Complete shortlist](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_antibmpnn_cdr_redesign/shortlist.csv).

### run_002_specialist_20261130

[Scientific report](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_002_specialist_20261130/scientific_report.md).

Same saved shortlist as `run_001_igdesign_antibmpnn_cdr_redesign`; displayed once above.

[Shortlist for this record](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_002_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 108 rows</summary>


Records: `run_001_igdesign_antibmpnn_cdr_redesign`, `run_002_specialist_20261130`, `run_004_igdesign_antibmpnn_review_specialist_20261125`.


[benchmark_comparison.csv](../../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_antibmpnn_cdr_redesign/benchmark_comparison.csv). Byte-identical copies are displayed once.


| measurement_class | endpoint_id | scope | generator | run_type | sampling_rule | region | value | units | n_samples | source |
|---|---|---|---|---|---|---|---|---|---|---|
| source_reported | EP-SCRMSD-REL-ABB2-HCDR1 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr1 | 0.359309583902359 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB2-HCDR2 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr2 | 0.3204104304313659 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB2-HCDR3 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr3 | 0.2987916469573974 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB2-HCDR123 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr123 | 0.3271302845986665 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB2-Fv | released positive control (Bimagrumab) | n/a | n/a | n/a | fv | 0.4350097775459289 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB3-HCDR1 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr1 | 0.3689630031585693 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB3-HCDR2 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr2 | 0.6996326446533203 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB3-HCDR3 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr3 | 0.8772169351577759 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB3-HCDR123 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr123 | 0.6819406343888474 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB3-Fv | released positive control (Bimagrumab) | n/a | n/a | n/a | fv | 0.7242016792297363 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB3-LM-HCDR1 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr1 | 0.4610897898674011 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB3-LM-HCDR2 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr2 | 0.699123740196228 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB3-LM-HCDR3 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr3 | 0.6228139400482178 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB3-LM-HCDR123 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr123 | 0.6025708816795781 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ABB3-LM-Fv | released positive control (Bimagrumab) | n/a | n/a | n/a | fv | 0.9210686683654784 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ESMFold-HCDR1 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr1 | 0.4362149238586426 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ESMFold-HCDR2 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr2 | 0.7643145322799683 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ESMFold-HCDR3 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr3 | 0.5768309235572815 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ESMFold-HCDR123 | released positive control (Bimagrumab) | n/a | n/a | n/a | hcdr123 | 0.607506948773234 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-SCRMSD-REL-ESMFold-Fv | released positive control (Bimagrumab) | n/a | n/a | n/a | fv | 1.1242821216583252 | A | 1 | Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24 |
| source_reported | EP-AAR-C (released aggregate) | released IF rows, HCDR3 scope (n=77) | IgDesign (paper) | redesign | best-of-N per row | hcdr1 | 1.0 | fraction | 77 | Bimagrumab-ACVR2B.csv |
| source_reported | EP-AAR-C (released aggregate) | released IF rows, HCDR3 scope (n=77) | IgDesign (paper) | redesign | best-of-N per row | hcdr2 | 1.0 | fraction | 77 | Bimagrumab-ACVR2B.csv |
| source_reported | EP-AAR-H3 (released aggregate) | released IF rows, HCDR3 scope (n=77) | IgDesign (paper) | redesign | best-of-N per row | hcdr3 | 1.0 | fraction | 77 | Bimagrumab-ACVR2B.csv |
| source_reported | EP-AAR-C (released aggregate) | released IF rows, HCDR123 scope (n=68) | IgDesign (paper) | redesign | best-of-N per row | hcdr1 | 1.0 | fraction | 68 | Bimagrumab-ACVR2B.csv |
| source_reported | EP-AAR-C (released aggregate) | released IF rows, HCDR123 scope (n=68) | IgDesign (paper) | redesign | best-of-N per row | hcdr2 | 1.0 | fraction | 68 | Bimagrumab-ACVR2B.csv |
| source_reported | EP-AAR-H3 (released aggregate) | released IF rows, HCDR123 scope (n=68) | IgDesign (paper) | redesign | best-of-N per row | hcdr3 | 1.0 | fraction | 68 | Bimagrumab-ACVR2B.csv |
| computed | EP-AAR-1SHOT | IgDesign hcdr3_only 1shot (n=1) | IgDesign | reconstruction (masked native-recovery framing) | 1shot | hcdr1 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | IgDesign hcdr3_only 1shot (n=1) | IgDesign | reconstruction (masked native-recovery framing) | 1shot | hcdr2 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | IgDesign hcdr3_only 1shot (n=1) | IgDesign | reconstruction (masked native-recovery framing) | 1shot | hcdr3 | 0.875 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | IgDesign hcdr3_only 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr1 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | IgDesign hcdr3_only 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr2 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | IgDesign hcdr3_only 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr3 | 0.875 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | IgDesign hcdr3_only 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-score | hcdr1 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | IgDesign hcdr3_only 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-score | hcdr2 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | IgDesign hcdr3_only 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-score | hcdr3 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | IgDesign hcdr123 1shot (n=1) | IgDesign | reconstruction (masked native-recovery framing) | 1shot | hcdr1 | 0.875 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | IgDesign hcdr123 1shot (n=1) | IgDesign | reconstruction (masked native-recovery framing) | 1shot | hcdr2 | 0.625 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | IgDesign hcdr123 1shot (n=1) | IgDesign | reconstruction (masked native-recovery framing) | 1shot | hcdr3 | 0.875 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | IgDesign hcdr123 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr1 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | IgDesign hcdr123 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr2 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | IgDesign hcdr123 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr3 | 0.875 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | IgDesign hcdr123 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-score | hcdr1 | 0.875 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | IgDesign hcdr123 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-score | hcdr2 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | IgDesign hcdr123 100 (n=100) | IgDesign | reconstruction (masked native-recovery framing) | bo100-score | hcdr3 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | AntiBMPNN hcdr3_only 1shot (n=1) | AntiBMPNN | reconstruction (masked native-recovery framing) | 1shot | hcdr1 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | AntiBMPNN hcdr3_only 1shot (n=1) | AntiBMPNN | reconstruction (masked native-recovery framing) | 1shot | hcdr2 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | AntiBMPNN hcdr3_only 1shot (n=1) | AntiBMPNN | reconstruction (masked native-recovery framing) | 1shot | hcdr3 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | AntiBMPNN hcdr3_only 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr1 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | AntiBMPNN hcdr3_only 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr2 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | AntiBMPNN hcdr3_only 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr3 | 0.875 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | AntiBMPNN hcdr3_only 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-score | hcdr1 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | AntiBMPNN hcdr3_only 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-score | hcdr2 | 1.0 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | AntiBMPNN hcdr3_only 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-score | hcdr3 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | AntiBMPNN hcdr123 1shot (n=1) | AntiBMPNN | reconstruction (masked native-recovery framing) | 1shot | hcdr1 | 0.875 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | AntiBMPNN hcdr123 1shot (n=1) | AntiBMPNN | reconstruction (masked native-recovery framing) | 1shot | hcdr2 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-1SHOT | AntiBMPNN hcdr123 1shot (n=1) | AntiBMPNN | reconstruction (masked native-recovery framing) | 1shot | hcdr3 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | AntiBMPNN hcdr123 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr1 | 0.875 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | AntiBMPNN hcdr123 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr2 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-BO100-ORACLE | AntiBMPNN hcdr123 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-oracle | hcdr3 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | AntiBMPNN hcdr123 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-score | hcdr1 | 0.75 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | AntiBMPNN hcdr123 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-score | hcdr2 | 0.625 | fraction | 1 | this run |
| computed | EP-AAR-BO100-SCORE | AntiBMPNN hcdr123 100 (n=100) | AntiBMPNN | reconstruction (masked native-recovery framing) | bo100-score | hcdr3 | 0.75 | fraction | 1 | this run |
| computed | EP-SCRMSD-BOLTZ2-HCDR1 | AntiBMPNN_hcdr123_085 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr1 | 0.3179 | A | 3 | sd=0.0563 |
| computed | EP-SCRMSD-BOLTZ2-HCDR2 | AntiBMPNN_hcdr123_085 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr2 | 0.407 | A | 3 | sd=0.0493 |
| computed | EP-SCRMSD-BOLTZ2-HCDR3 | AntiBMPNN_hcdr123_085 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr3 | 0.3337 | A | 3 | sd=0.0398 |
| computed | EP-SCRMSD-BOLTZ2-HCDR123 | AntiBMPNN_hcdr123_085 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr123 | 0.357 | A | 3 | sd=0.0319 |
| computed | EP-SCRMSD-BOLTZ2-FV | AntiBMPNN_hcdr123_085 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | fv | 0.5077 | A | 3 | sd=0.1056 |
| computed | EP-SCRMSD-BOLTZ2-HCDR1 | AntiBMPNN_hcdr123_086 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr1 | 0.2344 | A | 3 | sd=0.0054 |
| computed | EP-SCRMSD-BOLTZ2-HCDR2 | AntiBMPNN_hcdr123_086 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr2 | 0.4699 | A | 3 | sd=0.0368 |
| computed | EP-SCRMSD-BOLTZ2-HCDR3 | AntiBMPNN_hcdr123_086 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr3 | 0.2112 | A | 3 | sd=0.0079 |
| computed | EP-SCRMSD-BOLTZ2-HCDR123 | AntiBMPNN_hcdr123_086 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr123 | 0.3271 | A | 3 | sd=0.0176 |
| computed | EP-SCRMSD-BOLTZ2-FV | AntiBMPNN_hcdr123_086 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | fv | 0.3797 | A | 3 | sd=0.0757 |
| computed | EP-SCRMSD-BOLTZ2-HCDR1 | AntiBMPNN_hcdr123_087 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr1 | 0.2485 | A | 3 | sd=0.0345 |
| computed | EP-SCRMSD-BOLTZ2-HCDR2 | AntiBMPNN_hcdr123_087 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr2 | 0.5607 | A | 3 | sd=0.0499 |
| computed | EP-SCRMSD-BOLTZ2-HCDR3 | AntiBMPNN_hcdr123_087 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr3 | 0.1677 | A | 3 | sd=0.0443 |
| computed | EP-SCRMSD-BOLTZ2-HCDR123 | AntiBMPNN_hcdr123_087 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr123 | 0.3684 | A | 3 | sd=0.0297 |
| computed | EP-SCRMSD-BOLTZ2-FV | AntiBMPNN_hcdr123_087 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | fv | 0.2863 | A | 3 | sd=0.0186 |
| computed | EP-SCRMSD-BOLTZ2-HCDR1 | AntiBMPNN_hcdr3_only_048 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr1 | 0.2432 | A | 3 | sd=0.029 |
| computed | EP-SCRMSD-BOLTZ2-HCDR2 | AntiBMPNN_hcdr3_only_048 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr2 | 0.3699 | A | 3 | sd=0.0573 |
| computed | EP-SCRMSD-BOLTZ2-HCDR3 | AntiBMPNN_hcdr3_only_048 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr3 | 0.1775 | A | 3 | sd=0.0178 |
| computed | EP-SCRMSD-BOLTZ2-HCDR123 | AntiBMPNN_hcdr3_only_048 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr123 | 0.277 | A | 3 | sd=0.0242 |
| computed | EP-SCRMSD-BOLTZ2-FV | AntiBMPNN_hcdr3_only_048 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | fv | 0.29 | A | 3 | sd=0.0413 |
| computed | EP-SCRMSD-BOLTZ2-HCDR1 | AntiBMPNN_hcdr3_only_049 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr1 | 0.3541 | A | 3 | sd=0.0108 |
| computed | EP-SCRMSD-BOLTZ2-HCDR2 | AntiBMPNN_hcdr3_only_049 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr2 | 0.4635 | A | 3 | sd=0.0487 |
| computed | EP-SCRMSD-BOLTZ2-HCDR3 | AntiBMPNN_hcdr3_only_049 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr3 | 0.1834 | A | 3 | sd=0.0174 |
| computed | EP-SCRMSD-BOLTZ2-HCDR123 | AntiBMPNN_hcdr3_only_049 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr123 | 0.3533 | A | 3 | sd=0.0265 |
| computed | EP-SCRMSD-BOLTZ2-FV | AntiBMPNN_hcdr3_only_049 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | fv | 0.3315 | A | 3 | sd=0.0517 |
| computed | EP-SCRMSD-BOLTZ2-HCDR1 | AntiBMPNN_hcdr3_only_050 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr1 | 0.2436 | A | 3 | sd=0.0717 |
| computed | EP-SCRMSD-BOLTZ2-HCDR2 | AntiBMPNN_hcdr3_only_050 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr2 | 0.2658 | A | 3 | sd=0.048 |
| computed | EP-SCRMSD-BOLTZ2-HCDR3 | AntiBMPNN_hcdr3_only_050 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr3 | 0.2477 | A | 3 | sd=0.013 |
| computed | EP-SCRMSD-BOLTZ2-HCDR123 | AntiBMPNN_hcdr3_only_050 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | hcdr123 | 0.2557 | A | 3 | sd=0.0307 |
| computed | EP-SCRMSD-BOLTZ2-FV | AntiBMPNN_hcdr3_only_050 (Boltz2 Fv-only, 3 replicates) | AntiBMPNN | redesign | 3-replicate mean | fv | 0.29 | A | 3 | sd=0.0197 |
| computed | EP-SCRMSD-BOLTZ2-HCDR1 | IgDesign_hcdr3_only_001 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr1 | 0.2375 | A | 3 | sd=0.0566 |
| computed | EP-SCRMSD-BOLTZ2-HCDR2 | IgDesign_hcdr3_only_001 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr2 | 0.3349 | A | 3 | sd=0.0458 |
| computed | EP-SCRMSD-BOLTZ2-HCDR3 | IgDesign_hcdr3_only_001 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr3 | 0.2021 | A | 3 | sd=0.0218 |
| computed | EP-SCRMSD-BOLTZ2-HCDR123 | IgDesign_hcdr3_only_001 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr123 | 0.2657 | A | 3 | sd=0.0336 |
| computed | EP-SCRMSD-BOLTZ2-FV | IgDesign_hcdr3_only_001 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | fv | 0.3263 | A | 3 | sd=0.0557 |
| computed | EP-SCRMSD-BOLTZ2-HCDR1 | IgDesign_hcdr3_only_002 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr1 | 0.1911 | A | 3 | sd=0.0038 |
| computed | EP-SCRMSD-BOLTZ2-HCDR2 | IgDesign_hcdr3_only_002 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr2 | 0.149 | A | 3 | sd=0.0193 |
| computed | EP-SCRMSD-BOLTZ2-HCDR3 | IgDesign_hcdr3_only_002 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr3 | 0.1583 | A | 3 | sd=0.0116 |
| computed | EP-SCRMSD-BOLTZ2-HCDR123 | IgDesign_hcdr3_only_002 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr123 | 0.1676 | A | 3 | sd=0.0033 |
| computed | EP-SCRMSD-BOLTZ2-FV | IgDesign_hcdr3_only_002 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | fv | 0.231 | A | 3 | sd=0.0292 |
| computed | EP-SCRMSD-BOLTZ2-HCDR1 | IgDesign_hcdr3_only_003 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr1 | 0.296 | A | 3 | sd=0.0625 |
| computed | EP-SCRMSD-BOLTZ2-HCDR2 | IgDesign_hcdr3_only_003 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr2 | 0.2346 | A | 3 | sd=0.0752 |
| computed | EP-SCRMSD-BOLTZ2-HCDR3 | IgDesign_hcdr3_only_003 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr3 | 0.2802 | A | 3 | sd=0.0324 |
| computed | EP-SCRMSD-BOLTZ2-HCDR123 | IgDesign_hcdr3_only_003 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | hcdr123 | 0.2765 | A | 3 | sd=0.0282 |
| computed | EP-SCRMSD-BOLTZ2-FV | IgDesign_hcdr3_only_003 (Boltz2 Fv-only, 3 replicates) | IgDesign | redesign | 3-replicate mean | fv | 0.2889 | A | 3 | sd=0.0144 |
| computed | EP-SCRMSD-BOLTZ2-FV | native control (unmodified Bimagrumab Fv) | n/a | positive control | 3-replicate mean | fv | 0.26442741144048804 | A | 3 | sd=0.00742770836259585 |


</details>


[Evaluation guide](../../README.md).

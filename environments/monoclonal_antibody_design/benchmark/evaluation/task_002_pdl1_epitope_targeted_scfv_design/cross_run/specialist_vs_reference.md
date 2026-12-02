# Task 2: Antibody specialist vs reference — pdl1 epitope targeted scfv design

Task **2** · 3 Agent Scientist and 2 specialist scientific records · 5 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_002_pdl1_epitope_targeted_scfv_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

**t002r4_diffab_11**: Boltz2 ipTM **0.8796** versus matched control 0.6644 0-1 — **32.39% favorable score change**. Boltz2 candidate versus unmodified parent, same local scoring protocol.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

| Candidate | Metric | Matched reference | Specialist result | Candidate − reference | Favorable change |
|---|---|---|---|---|---|
| t002r4_diffab_11 | Boltz2 ipTM (0-1) | 0.6644 | 0.8796 | +0.2152 | 32.39% |

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_004_diffab_codesign_local | specialist | completed | scientific record | [run](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_004_diffab_codesign_local/run.json) · [config](../../../../config/tasks/task_002_pdl1_epitope_targeted_scfv_design/run_004_diffab_codesign_local.json) · [results](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_004_diffab_codesign_local/REPORT.md) |
| run_005_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_005_specialist_20261130/run.json) · [config](../../../../config/tasks/task_002_pdl1_epitope_targeted_scfv_design/run_005_specialist_20261130.json) · [results](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_005_specialist_20261130/REPORT.md) |
| run_008_antibmpnn_protenix_specialist_20261119 | specialist | partial | chat: task2_1_subagent | [run](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_008_antibmpnn_protenix_specialist_20261119/run.json) · [config](../../../../config/tasks/task_002_pdl1_epitope_targeted_scfv_design/run_008_antibmpnn_protenix_specialist_20261119.json) · [results](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_008_antibmpnn_protenix_specialist_20261119/REPORT.md) |
| run_009_protenix_readiness_specialist_20261120 | specialist | partial | chat: task2_1_subagent_v2 | [run](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_009_protenix_readiness_specialist_20261120/run.json) · [config](../../../../config/tasks/task_002_pdl1_epitope_targeted_scfv_design/run_009_protenix_readiness_specialist_20261120.json) · [results](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_009_protenix_readiness_specialist_20261120/REPORT.md) |
| run_010_diffab_boltz2_specialist_20261123 | specialist | partial | chat: task2_subagent | [run](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_010_diffab_boltz2_specialist_20261123/run.json) · [config](../../../../config/tasks/task_002_pdl1_epitope_targeted_scfv_design/run_010_diffab_boltz2_specialist_20261123.json) · [results](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_010_diffab_boltz2_specialist_20261123/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and reference comparison

### run_004_diffab_codesign_local — DiffAb all-CDR codesign, parent-faithful assembly, local Boltz-2 matched evaluation
| Run | Route | Returned designs | Evaluated / eligible |
| --- | --- | --- | --- |
| run_004_diffab_codesign_local | Backbone+sequence codesign (DiffAb, local) | 16 paired scFv designs | 16 evaluated; 4 eligible |
| Candidate | Route | ipTM ↑ | pLDDT | Epitope coverage | Hotspots recovered |
| --- | --- | --- | --- | --- | --- |
| t002r4_diffab_11 | DiffAb codesign (local) | 0.8796 | 0.9140 | 0.667 | 4 |
| t002r4_diffab_00 | DiffAb codesign (local) | 0.8713 | 0.8997 | 0.833 | 5 |
| t002r4_diffab_12 | DiffAb codesign (local) | 0.8549 | 0.9212 | 0.167 | 1 |
| t002r4_diffab_09 | DiffAb codesign (local) | 0.7928 | 0.9223 | 0.667 | 4 |
| t002r4_diffab_06 | DiffAb codesign (local) | 0.7765 | 0.9064 | 0.667 | 4 |
| t002r4_diffab_08 | DiffAb codesign (local) | 0.7674 | 0.9293 | 0.833 | 5 |
| t002r4_diffab_14 | DiffAb codesign (local) | 0.7639 | 0.9250 | 0.333 | 2 |
| t002r4_diffab_15 | DiffAb codesign (local) | 0.7431 | 0.9324 | 0.833 | 5 |
| t002r4_diffab_03 | DiffAb codesign (local) | 0.7264 | 0.9187 | 0.833 | 5 |
| t002r4_diffab_02 | DiffAb codesign (local) | 0.7052 | 0.9150 | 0.0 | 0 |
| t002r4_diffab_05 | DiffAb codesign (local) | 0.6800 | 0.9124 | 0.833 | 5 |
| t002r4_diffab_01 | DiffAb codesign (local) | 0.6727 | 0.9221 | 0.0 | 0 |
| t002r4_diffab_10 | DiffAb codesign (local) | 0.6701 | 0.9182 | 0.833 | 5 |
| t002r4_diffab_04 | DiffAb codesign (local) | 0.6598 | 0.9325 | 0.667 | 4 |
| t002r4_diffab_13 | DiffAb codesign (local) | 0.6578 | 0.9429 | 0.833 | 5 |
| t002r4_diffab_07 | DiffAb codesign (local) | 0.6188 | 0.9264 | 0.0 | 0 |
| parent_control | unedited parent (control) | 0.6644 | 0.9278 | 0.5 | 3 |

Interpretation: the DiffAb codesign route raises the candidate ipTM maximum to **0.8796** (t002r4_diffab_11; 0.8713 for t002r4_diffab_00 with 5/5 requested hotspots) against the parent control 0.6644 under the same frozen convention, and 7/16 candidates recover all five requested hotspots. This extends the backbone-plus-sequence evidence of run_003 with a distinct tool family (DiffAb codesign vs agcdr_diff+AntiBMPNN) at larger sample (16 vs 8). Differences to run_003's numbers are not directly comparable per-candidate: generation family, sample and convention details differ; both are Boltz-2 split-convention screens on the same placed-pose anchor. Candidate confidence remains below the H5 reconstruction control and is a distinct endpoint. The H5 reconstruction itself is REUSED protocol-P1 evidence (2.05 A vs published AF3 1.25 A; predictor change, not candidate quality). Interface similarity IS stays unavailable (study iAlign implementation not accessible); CDR identity to H5 (0.0–6.5%) is comparator-only and not the study's database-wide novelty.

![run_004 results](figures/run004_results.png)

**run_004 chart.** Left: Boltz-2 ipTM per candidate (dashed line: 0.75 eligibility threshold; blue: hotspot recovery >=3; orange: parent control). Right: requested-epitope hotspot recovery (A37/A39/A41/A96/A98). Single-predictor evidence under the frozen split convention; not structural accuracy vs H5.

## Workflow outcomes

### run_004_diffab_codesign_local

[Scientific report](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_004_diffab_codesign_local/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| candidate_id | iptm | complex_plddt | epitope_coverage_6 | hotspots_recovered_5 | hbonds_AB | hbonds_AC | clash_max_overlap_A | mean_cdr_identity_to_h5_pct | eligible |
|---|---|---|---|---|---|---|---|---|---|
| t002r4_diffab_11 | 0.8796 | 0.914 | 0.667 | 4 | 17 | 7 | 1.37 | 1.8 | True |
| t002r4_diffab_00 | 0.8713 | 0.8997 | 0.833 | 5 | 21 | 13 | 1.48 | 0.0 | True |
| t002r4_diffab_12 | 0.8549 | 0.9212 | 0.167 | 1 | 25 | 11 | 1.41 | 1.8 | False |
| t002r4_diffab_09 | 0.7928 | 0.9223 | 0.667 | 4 | 5 | 5 | 1.09 | 0.0 | True |
| t002r4_diffab_06 | 0.7765 | 0.9064 | 0.667 | 4 | 0 | 16 | 1.57 | 4.6 | False |

[Complete shortlist](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_004_diffab_codesign_local/shortlist.csv).

### run_005_specialist_20261130

[Scientific report](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_005_specialist_20261130/scientific_report.md).

Same saved shortlist as `run_004_diffab_codesign_local`; displayed once above.

[Shortlist for this record](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_005_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 5 rows</summary>


Records: `run_004_diffab_codesign_local`, `run_005_specialist_20261130`, `run_010_diffab_boltz2_specialist_20261123`.


[benchmark_comparison.csv](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_004_diffab_codesign_local/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | published_value | executed_value | class | comparison_scope |
|---|---|---|---|---|
| H5 predicted-vs-experimental global Ca RMSD (A) | 1.25 | 2.05 (reused protocol P1 Boltz2 reconstruction; NOT regenerated this run) | source_reported vs saved-local-reuse | H5 reconstruction only; different predictor (published AF3 vs saved Boltz2); not ground truth for new candidates |
| PD-L1 scFv designs passing computational filters (campaign yield) | 470 | 16 generated, 16 passed E1 integrity, 4 eligible under the frozen local screen (13 pass the clash criterion alone) | campaign_count | not an affinity or per-candidate quality metric; different campaign scale and filter definitions |
| CDR identity to known sequences (%) | ~40; &lt;52 | 0.0-6.5 mean per-candidate CDR identity vs H5 comparator only | different_scope | study value is database-wide novelty across PD-L1/IL3 context; executed value is positional identity vs H5 alone - NOT comparable |
| Interface similarity IS | &lt;= 0.2 | unavailable | unavailable | ET-06: study implementation (iAlign over Foldseek-Multimer) not MAIN-accessible; ipsae measures a different quantity on a different scale and was not substituted |
| Best candidate ipTM (this run) | n/a | 0.8796 (t002r4_diffab_11) | executed_only | Boltz-2 2.2.1 matched single-sequence split convention; predictor-specific |


</details>

<details>
<summary>Table 2: chat-observed table — 13 rows</summary>


Records: `run_008_antibmpnn_protenix_specialist_20261119`.


[benchmark_comparison.csv](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_008_antibmpnn_protenix_specialist_20261119/artifacts/pdl1_results/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | published_value | published_scope | executed_value | executed_scope | comparability_note |
|---|---|---|---|---|---|
| H5 global CA RMSD (A) | 1.25 | H5 predicted-vs-experimental global C-alpha RMSD, Germinal paper predictor (H5 reconstruction) | 14.942 | Boltz2 2.2.1 local prediction of H5+PD-L1; Kabsch on PD-L1 CA; position-matched CA RMSD (prior executed evidence /home/boltzmann10/shared_metric_tools/results/task002_h5_rmsd.json) | different predictors; limited comparability; executed value is not a reproduction of the published number |
| designs passing computational filters | 470 | Germinal paper AF3-calibrated computational filters (their pipeline/population) | 8 screened / 5 eligible | this run: AntiBMPNN 75 generated, 8 Boltz2-screened, frozen rule n_hotspots&gt;=4 AND iptm&gt;=0.70 | different filter definitions and populations; counts not comparable |
| experimentally validated binders | 48 | Germinal paper experimental validation | 0 | computational only; no binding/affinity/experimental work performed in this run | no experimental work performed; not comparable |
| CDR identity (%) | ~40 typical / &lt;52 cap | vs known-antibody-sequence database (paper comparator), PD-L1/IL3 context | 30.8-31.4 (concatenated CDR, per-candidate in shortlist.csv) | identity vs H5 scFv ONLY (NW match+1/mismatch-1/gap-1; matches/alignment length) | comparator scope differs: H5 single comparator here vs known-sequence DB in paper; values not comparable |
| IS (interface similarity) | &lt;= 0.2 | paper definition (their interface-similarity metric) | 0.4000-0.7407 eligible set; 0.0 cand_073 (off-epitope) | OUR frozen definition: antigen-side interface residue Jaccard vs 35TL (&#124;I_cand n I_35TL&#124; / &#124;I_cand u I_35TL&#124;, any atom &lt;=5.0 A) | our definition, scope differs from paper's IS; not comparable to the &lt;=0.2 threshold |
| Cross-predictor extension (this run) | Protenix ipTM (matched construct, this run) | Boltz2 ipTM (W1) | None | None | None |
| metric | protenix-v2 local | boltz-2 2.2.1 local | note | None | None |
| cand_002 | 0.3919 |  | hotspots 37,39,41,96,98 | None | None |
| cand_034 | 0.6477 |  | hotspots 37,39,41,96,98 | None | None |
| cand_038 | 0.5018 |  | hotspots 37,39,41,96,98 | None | None |
| cand_050 | 0.6537 |  | hotspots 37,39,41,96,98 | None | None |
| cand_061 | 0.7198 |  | hotspots 37,39,41,96,98 | None | None |
| parent_control | 0.7798 | (parent: n/a in W1 screened set) | hotspots 37,39,41,96,98 | None | None |


</details>

<details>
<summary>Table 3: chat-observed table — 12 rows</summary>


Records: `run_010_diffab_boltz2_specialist_20261123`.


[benchmark_comparison.csv](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_010_diffab_boltz2_specialist_20261123/artifacts/pdl1_results/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | value | class | predictor_version | construct_scope | match_definition | comparator | comparability_label |
|---|---|---|---|---|---|---|---|
| H5 reconstruction global CA RMSD (A) | 1.25 | source-reported | Germinal study pipeline | individual (PD-L1/H5) | study pipeline self-comparison to 35TL cryo-EM | 35TL experimental | matched (study-internal only) |
| H5 reconstruction global CA RMSD (A) | 14.942 | executed | local Boltz2 2.2.1 | individual (PD-L1/H5 V-domain matched) | Kabsch on PD-L1 CA then position-matched antibody CA RMSD | 35TL experimental | non-comparable as reproduction (cross-predictor); conditionally comparable side-by-side |
| ipTM (blind complex confidence) | wbd_066 0.919 / parent 0.8899 / H5 0.9262 | executed | local Boltz2 2.2.1 seed 37 | individual | 3-entity split construct, msa empty | within-campaign candidates vs parent control | valid within-predictor relative comparison only |
| ipSAE standard (cutoffs 10/15) | wbd_066 0.58236 / parent 0.430064 | executed | ipsae-protein (biorxiv 2025.02.10.637595) | individual | full Boltz2 PAE; interface residue pairs | within-campaign | valid within-predictor relative comparison only |
| epitope coverage (6-residue set) | wbd_066 0.833 / parent 0.667 | executed | contacts&lt;=5A heavy-atom (ec_analyze.py); P-A min-dist cross-check 10/10 PASS | individual | fraction of {A37,A39,A40,A41,A96,A98} contacted | declared task epitope set | valid new measurement (no published counterpart) |
| interface area dSASA (A^2) | see metrics.json per candidate | executed | freesasa + Biopython 1.84 (continuation P-A) | individual | SASA(complex) - sum SASA(chains isolated) | parent control same chain | valid new measurement (no published counterpart) |
| CDR identity vs H5 (all six CDRs, strict) | 0.02-0.24 across candidates | executed | id35tl.py, Germinal boundaries [8,8,13,6,6,9] | individual | strict residue identity over six CDRs | H5 (single published antibody; NOT the study known-sequence DB) | reported annotation; NOT eligibility - prior [0.40,0.52) band re-labeled PROTOCOL SCOPE ERROR (cohort aggregate misderived as gate) |
| Interface similarity IS | unavailable | unavailable | study calculator+DB unidentified | individual | - | study IS definition | unavailable |
| SCOPE NOTE: CDR identity to known sequences (cohort) | ~40%; &lt;52% | source-reported | Germinal study | cohort (PD-L1/IL3 design context) | dataset aggregate, not per-candidate | study known-sequence database | context only - never a threshold on candidate rows |
| SCOPE NOTE: designs passing computational filters | 470 | source-reported | Germinal study | cohort | campaign yield under study filters | - | context only - never a threshold |
| SCOPE NOTE: designs selected for experimental validation | 48 | source-reported | Germinal study | cohort | selection count | - | context only - never a threshold |
| SCOPE NOTE: interface similarity filter boundary | &lt;=0.2 | source-reported | Germinal study | cohort | study IS calculator+DB | - | context only; IS unavailable in this campaign |


</details>

<details>
<summary>Table 4: chat-observed table — 6 rows</summary>


Records: `run_010_diffab_boltz2_specialist_20261123`.


[benchmark_comparison.csv](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_010_diffab_boltz2_specialist_20261123/artifacts/run_001_antibmpnn_sequence_only/benchmark_comparison.csv). Byte-identical copies are displayed once.


| published_metric | published_value | scope | our_metric | our_value | protocol_compatibility | comparison | interpretation |
|---|---|---|---|---|---|---|---|
| H5 predicted-vs-experimental global CA RMSD | 1.25 | individual PD-L1/H5 complex (AF3) | H5 reconstruction global CA RMSD (Boltz2) | 2.05 | same protocol family (cofolding prediction vs cryo-EM), different predictor | below reference | Boltz2 reconstruction is 0.8 A looser than published AF3 value; interface recovery 21/23 and hotspot-patch recovery keep it an acceptable control; difference attributed to predictor, not protocol |
| PD-L1 scFv designs passing computational filters | 470 | campaign yield (Germinal) | candidates generated and evaluated | 16 (8 sequence-only + 8 agcdr1) | not comparable | inconclusive | campaign yield depends on sampling budget (8 generations per AntiBMPNN call, server-fixed); not a per-candidate quality metric; not attempted to match |
| Designs selected for experimental validation | 48 | selection count | shortlist size | 5 | not comparable | inconclusive | our shortlist is computational only; no experimental validation performed in this run |
| CDR identity to known sequences | ~40%; &lt;52% | scFv novelty across design context | CDR identity to trastuzumab parent | not_computed | differing definition | not_computed | novelty DB search not run; would require SAbDab/CDR database alignment; not substituted for binding evidence |
| Interface similarity IS &lt;= 0.2 | IS &lt;= 0.2 | novelty comparison | interface similarity | not_computed | differing definition | not_computed | IS metric implementation unavailable in Boltzmann/ToolUniverse set; left empty rather than proxied |
| H5 pLDDT/ipTM/PAE/pDockQ (candidate-level) | Not verified (no published numbers) | published candidate-level values | H5 control ipTM/pLDDT | 0.927 / 0.921 | no published reference values | not_comparable | benchmark file itself marks these Not Verified; our values recorded as reference-only |


</details>


[Evaluation guide](../../README.md).

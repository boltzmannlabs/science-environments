# Task 5: Agent Scientist vs reference — gal3bp glycan aware interface refinement

Task **5** · 2 Agent Scientist and 2 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_005_gal3bp_glycan_aware_interface_refinement/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_antibmpnn_interface_refinement | Agent Scientist | completed | scientific record | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/REPORT.md) |
| run_002_igdesign_codesign | Agent Scientist | completed | scientific record | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/REPORT.md) |
| run_005_boltz2_prodigy_glycan_audit_normal_20261110 | Agent Scientist | partial | chat: task5 | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_005_boltz2_prodigy_glycan_audit_normal_20261110/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_005_boltz2_prodigy_glycan_audit_normal_20261110.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_005_boltz2_prodigy_glycan_audit_normal_20261110/REPORT.md) |
| run_006_antibmpnn_igdesign_colabfold_normal_20261114 | Agent Scientist | partial | chat: task5_1 | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_006_antibmpnn_igdesign_colabfold_normal_20261114/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_006_antibmpnn_igdesign_colabfold_normal_20261114.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_006_antibmpnn_igdesign_colabfold_normal_20261114/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## Gal-3BP — multi-workflow interface comparison


Two completed computational workflows share a reference-complex context and matched candidate evaluation. **G3BPD-14** from AntiBMPNN has the highest rank-1 ipTM (**0.68**). **G3I-03** from IgDesign has the most favorable candidate Prodigy energy (**−9.2 kcal/mol**, equal to the reference) and the lowest recorded simplified glycan occlusion (**213.3 Å²**). These are metric-specific observations alongside the ensemble measurements below.

### Completed workflows

| Run | Generated | Unique / retained | Evaluated | Best ipTM ↑ | Lowest ΔG ↓ |
| --- | --- | --- | --- | --- | --- |
| run_001_antibmpnn_interface_refinement | 20 | 19 | 3 | 0.68 | -8.7 |
| run_002_igdesign_codesign | 100 | 97 | 3 | 0.29 | -9.2 |

### Matched reference endpoints

| Comparator | Rank-1 ipTM | Predicted ΔG (kcal/mol) | Simplified glycan occlusion (Å²) |
| --- | --- | --- | --- |
| Reference prediction | 0.32 | -9.2 | 245.3 |

### Candidate comparison across workflows

Bold values are favorable to the reference in that column. Persistence is the number of rank-1 contact pairs present in at least three of five models, divided by the rank-1 pair count.

| Candidate | Workflow | ipTM ↑ | ΔG ↓ kcal/mol | Occlusion ↓ Å² | Contact persistence | Model RMSD range Å |
| --- | --- | --- | --- | --- | --- | --- |
| G3BPD-14 | AntiBMPNN | **0.68** | -8.7 | **222.2** | 0/6 | 6.12–41.83 |
| G3BPD-04 | AntiBMPNN | **0.66** | -8.7 | **217.2** | 0/7 | 6.22–45.30 |
| G3BPD-17 | AntiBMPNN | **0.56** | -8.6 | **217.5** | 0/2 | 11.34–37.31 |
| G3I-01 | IgDesign | 0.29 | -9.1 | **217.1** | 0/18 | 5.78–51.39 |
| G3I-02 | IgDesign | 0.29 | -8.4 | **220.6** | 0/22 | 33.32–50.39 |
| G3I-03 | IgDesign | 0.29 | -9.2 | **213.3** | 0/19 | 15.21–39.31 |

All six candidates have **zero** counted glycan–antibody clashes under the saved simplified glycan model. Interface-persistence pairs use the saved Cα contact definition and are distinct from heavy-atom interaction counts.

### Metric leaders

| Criterion | Candidate | Value | Reference comparison |
| --- | --- | --- | --- |
| Rank-1 ipTM | **G3BPD-14** | **0.68** | **+0.36** versus 0.32 |
| Candidate predicted energy | **G3I-03** | −9.2 kcal/mol | Equal to reference |
| Simplified glycan occlusion | **G3I-03** | **213.3 Å²** | **−32.0 Å²** versus 245.3 |

### Benchmark interpretation

The AntiBMPNN candidates lead interface confidence, with rank-1 ipTM **0.56–0.68**, versus **0.29** for the three IgDesign candidates and **0.32** for the matched reference. IgDesign contributes the candidate with energy equal to the reference and the lowest modeled glycan occlusion. The glycan values quantify the saved simplified local occlusion model; the published epitope-accessibility analysis retains its own construct and area definition in `reference.md`.

The ensemble measurements qualify these favorable endpoints: **zero rank-1 contact pairs persist in at least three of five models** for every evaluated candidate, and inter-model interface RMSD spans **5.78–51.39 Å** across the six candidates. The candidate highlights therefore identify the strongest observed confidence, energy or occlusion result within these calculations, while the recorded ensemble evidence shows substantial pose variability.

### Results figures

![Calculated candidate and workflow comparison](figures/results_comparison.png)

**Results chart.** Blue identifies AntiBMPNN candidates and teal identifies IgDesign candidates; dashed lines mark the matched reference prediction. The panels compare interface confidence, predicted energy, simplified glycan occlusion and inter-model interface RMSD. These complementary endpoints distinguish a favorable single-model score from ensemble pose consistency.

![Executed workflow steps](figures/workflow_results.png)

**Workflow diagram.** Both lanes start from the prepared reference context and proceed through generation, candidate retention and matched evaluation. The final checks cover predicted energy, the stated glycan model and interface consistency across models.

### Saved evidence

[run_001_antibmpnn_interface_refinement: metrics](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/metrics.csv) · [run_001_antibmpnn_interface_refinement: shortlist](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/shortlist.csv) · [run_001_antibmpnn_interface_refinement: report](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/scientific_report.md) · [run_002_igdesign_codesign: metrics](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/metrics.csv) · [run_002_igdesign_codesign: shortlist](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/shortlist.csv) · [run_002_igdesign_codesign: report](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/scientific_report.md). [Published reference](../../../definitions/task_005_gal3bp_glycan_aware_interface_refinement/reference.md).

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 9 rows</summary>


Records: `run_001_antibmpnn_interface_refinement`.


[benchmark_comparison.csv](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | study_reported_value | this_work_value | candidate | verdict | notes |
|---|---|---|---|---|---|
| interface interactions (ref complex) | 161 (ref) / 165 (candidate) | 26 residue pairs; 1387 atom contacts (ref) | BDBV43_reference | not_comparable | study full text unobtainable (NEEDS_INPUT); definitions of 'interaction' unknown; our values from AFM model |
| H-bond share of interactions | ~67% | 4.7% (9/193 donor-acceptor class) / 9 H-bonds total | BDBV43_reference | not_comparable | same NEEDS_INPUT caveat; different contact definition |
| interface RMSD selection boundary | 5 A (heated MD replicas, 3 replicas) | 18-28 A across 5 independent AFM models; 0/130 pairs persist in &gt;=3 models | BDBV43_reference | not_comparable | predictor sampling is not heated-MD replica sampling; protocol incomparable |
| E1 glycan dSASA | 2.9 A2 (study definition) | 245.3 A2 occlusion at N344 (simplified model, BACK-domain window) | BDBV43_reference | not_comparable | E1 epitope residue list NEEDS_INPUT; simplified glycan model per skill script conventions |
| engine confidence, ref vs redesigned | not reported in abstract | iptm 0.32 ref -&gt; 0.68/0.66/0.56 (G3BPD-14/04/17) | G3BPD-14 | computational_only | confidence is not affinity; redesigned CDRs predicted more confident interfaces |
| binding affinity (Prodigy) | not reported in obtainable text | -9.2 ref; -8.6 to -8.7 candidates (kcal/mol) | G3BPD-14 | computational_only | Prodigy ICC predicted values, not measurements |
| glycan occlusion dSASA (candidates; simplified model, N344, C276-350) | 2.9 A2 (E1, study definition) | 222.2 / 217.2 / 217.5 A2 (G3BPD-14/-04/-17) | G3BPD-14/-04/-17 | not_comparable | same conventions as reference; study E1 residues NEEDS_INPUT |
| interface persistence (candidates) | study: Mut1 stable across 3 heated-MD replicas (per task md) | 0/6, 0/7, 0/2 rank-1 pairs persist &gt;=3/5 AFM models; inter-model RMSD 6.1-45.3 A | G3BPD-14/-04/-17 | not_comparable | predictor sampling != heated-MD replicas; no candidate shows a reproducible pose |
| Mut1 published comparator | 165 interactions (study) | not re-generated; Mut1 sequence/metrics NEEDS_INPUT | - | not_comparable | retained as published control only per task constraint |


</details>

<details>
<summary>Table 2: scientific table — 4 rows</summary>


Records: `run_002_igdesign_codesign`.


[benchmark_comparison.csv](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | published_value | our_value | scope | comparability | note |
|---|---|---|---|---|---|
| interface iptm (IgDesign candidates) | study: n/a (Mut1 metrics NEEDS_INPUT) | 0.27-0.29 across 15 models (3 cand x 5 ranks) | G3I-01/02/03 vs AFM ref | not_comparable | no confidence gain vs reference band 0.26-0.32; engine differs from AntiBMPNN run yet conclusion matches |
| Prodigy dG | Mut1 study value NEEDS_INPUT | -9.1 / -8.4 / -9.2 kcal/mol | matched rank-1 models | not_comparable | G3I-01/03 tie the reference -9.2; not an improvement |
| interface persistence | study: Mut1 stable in heated-MD (task md) | 0/18, 0/22, 0/19 rank-1 pairs persist &gt;=3/5; RMSD 5.8-51 A | predictor sampling | not_comparable | same non-persistence verdict as AntiBMPNN run; two independent engines agree |
| glycan occlusion dSASA | 2.9 A2 (E1, study def) | 217.1 / 220.6 / 213.3 A2 (simplified N344 model) | C276-350 window | not_comparable | 0 clashes each; conventions as recorded in run run_001_antibmpnn_interface_refinement |


</details>


[Evaluation guide](../../README.md).

# Task 5: Agent Scientist vs antibody specialist — gal3bp glycan aware interface refinement

Task **5** · 2 Agent Scientist and 2 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

[Published reference and metric definitions](../../../definitions/task_005_gal3bp_glycan_aware_interface_refinement/reference.md).

## Specialist result highlight

**G3BP-F1-15**: OASis conservative min chain percentile **0.48686** versus matched control 0.290561 0-1 — **67.56% favorable score change**. OASis conservative minimum-chain percentile, same database and CTRL-REF; humanness descriptor.

## All scientific runs

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_antibmpnn_interface_refinement | Agent Scientist | completed | scientific record | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/REPORT.md) |
| run_002_igdesign_codesign | Agent Scientist | completed | scientific record | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign/REPORT.md) |
| run_003_antibmpnn_e1matched | specialist | completed | scientific record | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_003_antibmpnn_e1matched/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_003_antibmpnn_e1matched.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_003_antibmpnn_e1matched/REPORT.md) |
| run_004_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_004_specialist_20261130/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_004_specialist_20261130.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_004_specialist_20261130/REPORT.md) |

## Linked chat evidence

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_005_boltz2_prodigy_glycan_audit_normal_20261110 | Agent Scientist | partial | chat: task5 | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_005_boltz2_prodigy_glycan_audit_normal_20261110/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_005_boltz2_prodigy_glycan_audit_normal_20261110.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_005_boltz2_prodigy_glycan_audit_normal_20261110/REPORT.md) |
| run_006_antibmpnn_igdesign_colabfold_normal_20261114 | Agent Scientist | partial | chat: task5_1 | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_006_antibmpnn_igdesign_colabfold_normal_20261114/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_006_antibmpnn_igdesign_colabfold_normal_20261114.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_006_antibmpnn_igdesign_colabfold_normal_20261114/REPORT.md) |
| run_007_antibmpnn_biophi_specialist_20261123 | specialist | partial | chat: task5_subagent | [run](../../../../runs/task_005_gal3bp_glycan_aware_interface_refinement/run_007_antibmpnn_biophi_specialist_20261123/run.json) · [config](../../../../config/tasks/task_005_gal3bp_glycan_aware_interface_refinement/run_007_antibmpnn_biophi_specialist_20261123.json) · [results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_007_antibmpnn_biophi_specialist_20261123/REPORT.md) |

## How to read the comparison

Use the two reference reports above for candidate tables, score direction, matched controls and complete workflow coverage. Agent modes are shown side by side; their differing workflows, budgets and evaluators do not constitute a controlled delegation experiment.

## Detailed workflow comparison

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


### run_003_antibmpnn_e1matched (2026-11-24)

A third completed workflow evaluates the AntiBMPNN 40-candidate library (reused by scientific identity from terminal-Success job 6b001b888113790ff9a8b5d5) on a paper-exact E1 spine (mature 202-281) with full-side-chain complexes, a frozen Man5GlcNAc2-scale glycan proxy, Prodigy, 21/21 MD replicas (3 seeds x 1.0 ns GBn2 per arm) and MolProbity QC, against CTRL-REF (WT) and the Mut1 published control.

| Arm | Role | Contacts <=5 A | E1 contacts | H-bonds | Prodigy dG | rank-1 ipTM | AFM on-E1 models | MD max iRMSD | MD all <=5 A |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| CTRL-REF | reference | 838 | 35 | 6 | -17.2 | 0.3 | 5/5 | 5.86 A | no |
| CTRL-MUT1 | published control | 760 | 23 | 6 | -17.4 | 0.72 | 0/5 | 4.83 A | yes |
| G3BP-F1-02 | candidate | 628 | 18 | 10 | -16.2 | 0.28 | 0/5 | 4.1 A | yes |
| G3BP-F1-15 | candidate | 680 | 65 | 2 | -15.9 | 0.29 | 0/5 | 4.46 A | yes |
| G3BP-F1-33 | candidate | 634 | 61 | 6 | -17.0 | 0.32 | 0/5 | 6.95 A | no |
| G3BP-F1-34 | candidate | 640 | 57 | 5 | -15.8 | 0.31 | 2/5 | 3.37 A | yes |
| G3BP-F1-37 | candidate | 657 | 51 | 2 | -16.3 | 0.31 | 0/5 | 4.14 A | yes |

Observations (metric-specific; none is an affinity measurement): **G3BP-F1-34** has the lowest worst-replica iRMSD (3.37 A), highest contact persistence (0.644) and is the only candidate with on-E1/template de novo models (2/5 incl. rank-1). **CTRL-MUT1** keeps all replicas <=5 A and the most favorable Prodigy dG (-17.4), but its de novo mode is off-E1 (flagged, never pooled). Salt bridges are 0 on every arm - in this template pose VH D58 and antigen K169 (FL K187) are ~45 A apart, so the paper's L58D-K187 bridge is geometrically absent here (template-vs-study difference, disclosed). Glycan proxy: E1 dSASA 0.0 on every arm (core conformers >=16.9 A from E1); global per-site sums 188-192 A^2; 0 glycan-antibody clashes. MolProbity clashscores 0.16-0.99 (all acceptable). Humanness NOT COVERED (BioPhi unavailable); optional StaB-ddG tier dropped with reason (tool selects its own replacements).

Standing guards unchanged: in-house 1 ns boundary outcomes are protocol-incomparable to the paper's heated hMD selection; ipTM is confidence, not affinity; the glycan proxy is never numerically compared to 2.9/~1299 A^2. Full details: [run_003 results](../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_003_antibmpnn_e1matched/scientific_report.md).

[Evaluation guide](../../README.md).

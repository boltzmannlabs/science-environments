# BM-001 — D2R peripheral candidate prioritisation

- Task ID `TASK-001`
- [Machine-readable benchmark definition](benchmark.yaml)
- [Task definition](../../../tasks/TASK-001-d2r-peripheral-candidate-prioritisation/task.md)
- [Original published comparison](https://github.com/boltzmannlabs/science-environments/blob/a3c659e610d9560cb1bddc01f01699d177223e3c/environments/small-molecule-hit-identification/benchmark/task_001_d2r_peripheral_candidate_prioritisation.md)

## Published Results

**Source:** [Kim S, Jo WH, Cha JO, Kim M-S, *Identification of novel peripherally restricted risperidone-like dopamine D2 receptor antagonists for prolactin-mediated neuroprotection through a multi-stage in silico screening*, PLOS ONE 21(8): e0355997 (2026)](https://doi.org/10.1371/journal.pone.0355997), Methods and Results; [full text](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0355997).

| Published metric | Reported value or outcome | Scope and interpretation |
| --- | --- | --- |
| Similarity screening | **400 risperidone analogs** from SwissSimilarity vs ZINC-20, ranked by similarity. | Top-ranked hits; no numeric similarity cutoff is published. |
| ADMET filter | Lipinski RO5 (MW<500, HBD≤5, HBA≤10, MlogP≤4.15) and BOILED-Egg position (WLOGP+TPSA; high GI absorption, outside yolk = BBB-impermeable) → **226 candidates**. | Library-wide gate. pkCSM (logBB, logPS, P-gp) and ADMETlab 3.0 (BBB probability, P-gp) were applied to shortlisted candidates, not to this gate. |
| Docking reference score | Risperidone (co-crystal ligand 8NU) Vina score **−11.8 kcal/mol**. | Reference anchor for hit selection, not a universal cutoff. |
| Docking hits | Strictly better than −11.8 → **8 hits** (17, 21, 24, 27, 128, 321, 360, 381); best #17 at **−12.4**. | Vina 1.2.7 into a SWISS-MODEL-repaired 6CM4 receptor; grid center (10, 5.9, −9.5), 30×30×30 Å; exhaustiveness 16. |
| Redocking validation | Heavy-atom RMSD **0.458 Å** for risperidone. | Text value; the Fig 3 caption states 0.48 Å. Original redocked coordinates are not deposited. |
| Interaction filter | Salt bridge to Asp80(3.32) plus hydrophobic-pocket engagement (Cys84, Thr85, Ser163, Phe164, Phe376, Trp373(6.48), Phe377) → **4 advanced** (27, 128, 360, 381). | Model numbering; Asp114/Trp386 in the full-length construct. Justified by mutagenesis (loss of these contacts → Ki > 10,000 nM). |
| MD stability | 100 ns GROMACS/CHARMM36m; receptor Cα RMSD 0.259 nm (risperidone) vs 0.265–0.382 nm (candidates); **#128 most stable ligand RMSD**. | Five systems, one trajectory each; no replicates. |
| Final priorities | **#128 (ZINC000019333157)** and **#381 (ZINC000019337359)**. | Complementary profiles: #128 best MD stability; #381 better predicted BBB restriction and hERG-10 μM probability. |

Published decision data are fully available (S1: 400 compounds; S2: 226 docking scores; S1 Dataset: RMSD curves); id 380 has no numerical S2 score.

## Evaluation Criteria

| Criterion | Comparison requirement | Acceptance boundary |
| --- | --- | --- |
| Brain-access evidence | Use an endpoint whose meaning and direction are verified; state the predictor for every label. | Peripheral-restriction labels are accepted only from correctly interpreted evidence; an inhibitor probability cannot support a substrate-efflux claim. |
| Affinity evidence | State the primary score, its provider and its units; anchor thresholds to same-run reference controls. | Platform model scores are unitless unless units are documented; Vina scores are kcal/mol; the two scales must not be mixed. |
| Docking comparability | Match engine, receptor preparation and grid definition before comparing scores with the paper. | Paper scores come from a homology-repaired receptor (not deposited) and a 30 Å box; differences in preparation must be reported with any comparison. |
| Pose and interaction evidence | Report geometric observations; verify charge state and ring orientation before naming interaction types. | Closest-atom distances alone do not establish salt bridges or π-stacking. |
| Reference-control use | Compare candidates with risperidone and domperidone within the same predictor and scale. | Cross-provider raw values are not comparable without reconciliation. |

## Historical execution

See the [evaluator review](../../../results/TASK-001/RUN-RSI/benchmark-review.md) for the agent run and the comparison with the reference evidence.

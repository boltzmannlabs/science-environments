# BM-002 — SARS-CoV-2 Mpro hit prioritisation

- Task ID `TASK-002`
- [Machine-readable benchmark definition](benchmark.yaml)
- [Task definition](../../../tasks/TASK-002-sars-cov2-mpro-hit-prioritisation/task.md)
- [Original published comparison](https://github.com/boltzmannlabs/science-environments/blob/a3c659e610d9560cb1bddc01f01699d177223e3c/environments/small-molecule-hit-identification/benchmark/task_002_sars_cov2_mpro_hit_prioritisation.md)

## Published Results

**Source:** [El Aissouq A, Chedadi O, Bouachrine M, Ouammou A, *Identification of Novel SARS-CoV-2 Inhibitors: A Structure-Based Virtual Screening Approach*, Journal of Chemistry 2021, 1901484 (2021)](https://doi.org/10.1155/2021/1901484), Table 1, Figures 1–6; [author data set](https://github.com/ELAISS-OUQ/SARS-CoV-2-inhibitors).

| Published metric | Reported value or outcome | Scope and interpretation |
| --- | --- | --- |
| Reference controls | **Ritonavir −7.4; remdesivir −8.3 kcal/mol** | Table 1, Vina. |
| Top-20 binding scores | **−8.1 to −9.6 kcal/mol** | Table 1: 16 DrugBank, 4 literature compounds. |
| Strongest hits | **Lifirafenib, dihydroergocornine and DB11913, each −9.6 kcal/mol** | Table 1. |
| Second screen, AutoDock 4.2 | **−7.69 to −10.08 kcal/mol**; best **PF-03715455** | Table 1. |
| Final three compounds | **PF-03715455, lifirafenib and Mol181** | Selected after the AutoDock 4.2 screen. |
| H-bond residues | PF-03715455: **GLU166, CYS145, LEU141**. Lifirafenib: **ALA191, THR190, GLU166**. Mol181: **CYS145, HIS41** | Section 3.2, Figures 2–4. Catalytic dyad: CYS145, HIS41. |
| Docking settings | **PyRx 0.8 AutoDock Vina; centre (−9.63, 11.33, 70.50) Å; size (13.24, 20.25, 13.21) Å; exhaustiveness 8** | Section 2.3. |

No re-docking validation, score uncertainty or experimental affinity is reported. Deposited Vina outputs: [deposited scores](https://github.com/boltzmannlabs/science-environments/blob/2bf46f0ef9a11e3cd30b23cc8be2a5ac6b2555d9/environments/hit-identification/benchmark/task_002_deposited_docking_scores.csv); [Table 1](https://github.com/boltzmannlabs/science-environments/blob/2bf46f0ef9a11e3cd30b23cc8be2a5ac6b2555d9/environments/hit-identification/benchmark/task_002_published_table1.csv).

## Evaluation Criteria

| Criterion | Comparison requirement | Acceptance boundary |
| --- | --- | --- |
| Reference controls | Dock remdesivir and ritonavir in the same run as the candidates. | −8.3 and −7.4 kcal/mol; references, not thresholds. |
| Docking comparability | Match engine, receptor, box and ligand preparation, or declare each difference. | PyRx 0.8, exhaustiveness 8, 13.24 × 20.25 × 13.21 Å box; other settings are an adapted reproduction. |
| Shortlist recovery | Compare identifiers with the 20 Table 1 compounds; report the rank of each. | 18 of the 20 are in the supplied library. |
| Priority selection | Compare the three priorities with PF-03715455, lifirafenib and Mol181. | The published three follow an AutoDock 4.2 re-score and interaction analysis. |
| Interaction residues | Name the catalytic residues and contact criterion; measure them from the pose. | Catalytic dyad: **CYS145, HIS41**. |

## Historical execution

See the [evaluator review](../../../results/TASK-002/RUN-20261113-92fadb/benchmark-review.md) for the agent run and the comparison with the reference evidence.

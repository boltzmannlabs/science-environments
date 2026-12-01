# BM-002 — historical evaluator review

- Task ID `TASK-002`
- Run ID `RUN-20261113-92fadb`
- [Benchmark definition and published reference](../../../benchmark/definitions/BM-002/README.md)

## Output reconciliation

The Vina CSV contains 3,876 rows: 3,869 successful pose-score rows and seven platform-recorded failure rows. 390 of 397 candidates and both controls scored; seven candidates failed. Each failure row carries `Score=100.0`, `Pose=-1`, and a `Docking failed` interaction reason. The SDF archive contains 392 entries, covering the 390 scored candidates and both controls. One separate library entry was excluded before submission. [Per-entry coverage](../../../runs/TASK-002/RUN-20261113-92fadb/output-coverage.csv) · [Execution trace](../../../runs/TASK-002/RUN-20261113-92fadb/execution-trace.json) · [Agent assessment](assessment.json)

The agent report describes the seven entries as valid scores with missing pose artifacts. The platform markers identify them as docking failures, so the comparison below uses 390 successfully scored candidates. [Original evaluator review](https://github.com/boltzmannlabs/science-environments/blob/a3c659e610d9560cb1bddc01f01699d177223e3c/environments/small-molecule-hit-identification/benchmark/task_002_sars_cov2_mpro_hit_prioritisation.md)

## Agent Results

Result files: [original agent report](agent-report.md).

| Stage | Agent execution | Outcome |
| --- | --- | --- |
| Docking | Platform Vina on 397 candidates and two controls, exhaustiveness 16 | 390/397 candidates and 2/2 controls scored. Seven candidates failed. |
| Pose export | SDF archive mapped by ligand number to the score CSV | 392/399 entries have SDFs. The seven failed candidates have no SDF export. |
| Reference controls | Same run | Remdesivir −7.664; ritonavir −7.239 kcal/mol |
| Active-site engagement | Per-pose pocket contacts; dyad qualifier CYS145/HIS164 | All 20 poses in the N3 pocket, each within 4 Å of HIS41 or CYS145 |
| Shortlist | 20 lowest Vina scores | DB12457, DB03363, DB12318, DB14773, DB00696, DB13345, DB11878, DB000320, DB11913, DB04023, DB06455, DB02498, DB14859, DB00303, DB00673, DB00402, DB00203, DB01232, DB06590, DB12760 |
| Final priorities | Score, catalytic engagement, pocket contacts, H-bonds | DB03363, DB04023, DB00303 |

**Overlap with the paper: shortlist 5/18, priorities 0/3.**

**Scores for the paper's 20 top hits**

| Compound | Paper Vina (kcal/mol) | Agent Vina (kcal/mol) | Agent rank |
| --- | ---: | ---: | ---: |
| Lifirafenib (DB14773) | −9.6 | −8.951 | 4 |
| DB11913 | −9.6 | −8.561 | 9 |
| Dihydroergocornine (DB11273) | −9.6 | −7.665 | 75 |
| Dihydroergocristine (DB13345) | −9.5 | −8.824 | 6 |
| Relacorilant (DB14976) | −9.5 | — | not in library |
| Irinotecan (DB00762) | −9.2 | −8.219 | 26 |
| Ergotamine (DB00696) | −9.1 | −8.928 | 5 |
| Mol181 | −9.1 | −7.581 | 86 |
| Mol187 | −9.0 | −8.283 | 22 |
| Laniquidar (DB12799) | −8.9 | −8.020 | 35 |
| Dihydro-alpha-ergocryptine (DB11274) | −8.9 | −8.258 | 23 |
| Saquinavir (DB01232) | −8.9 | −8.362 | 18 |
| Fostemsavir (DB11796) | −8.8 | −7.355 | 136 |
| Imatinib (DB00619) | −8.8 | −8.159 | 29 |
| PF-03715455 (DB12138) | −8.8 | −7.599 | 85 |
| Fenebrutinib (DB14785) | −8.7 | −7.833 | 52 |
| Simeprevir (DB06290) | −8.7 | −7.830 | 53 |
| Umbralisib (DB14989) | −8.7 | — | not in library |
| Mol184 | −8.2 | −7.517 | 95 |
| Mol188 | −8.1 | −7.280 | 158 |

Agent ranks are positions among the 390 successfully scored candidates, as reported by the original evaluator. An em dash indicates an entry outside the supplied library.

Agreement (Spearman ρ): 0.60 (n = 243, deposited scores); 0.65 (n = 18, Table 1).

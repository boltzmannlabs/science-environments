# BM-001 — historical evaluator review

- Task ID `TASK-001`
- Run ID `RUN-RSI`
- [Benchmark definition and published reference](../../../benchmark/definitions/BM-001/README.md)

## Agent Results

Executed on the Boltzmann platform; result files preserved unchanged in [original agent report](agent-report.md).

| Stage | Agent execution | Outcome |
| --- | --- | --- |
| Affinity prediction | Platform binding-affinity model on all 400 compounds + controls (unitless scores) | 400 + 2 control predictions; Tier-A bar = domperidone (−0.938) → **30 compounds** |
| Property prediction | Platform Property_Prediction (Caco-2, MW, TPSA, LogP, HBD/HBA) | 398/400 (ids 195/290 failed) |
| Brain access | Platform BBB/HIA labels constant → ADMETlab 3.0 `P(BCRP+)` with a domperidone-calibrated bar (0.1237) | Criterion unsupported: the endpoint is inhibitor probability, not substrate efflux |
| Docking | Platform Vina on all 400 (23 Å box at 9.925, 5.846, −9.582; exhaustiveness 16) | 3,993 poses; 400 best scores |
| Pose check | Closest-atom distances to Asp114/Trp386; DiffDock on 20 of 26 Tier-A compounds | 111: 3.30/3.72 Å (in range); 120: 4.17/5.38 Å (weak) |
| Shortlist | Affinity-ranked Tier-A, controls excluded | **3, 5, 111, 2, 19, 25, 120, 10** |
| Final priorities | Highest BCRP scores among top-ranked | **111 and 120** — selection basis invalid as interpreted |

**Overlap with the paper: shortlist 0/8, priorities 0/2.** Both agent priorities are BBB-permeable in the paper's SwissADME table; both paper priorities are BBB-restricted — a predictor disagreement between workflows.

**Scores for the paper's 8 shortlisted compounds**

| Compound ID | Paper Vina score (kcal/mol) | Agent Vina score (kcal/mol) | Agent affinity score (unitless) |
| ---: | ---: | ---: | ---: |
| 17 | −12.4 | −12.041 | −0.103 |
| 21 | −11.9 | −12.579 | −1.130 |
| 24 | −11.9 | −11.214 | −0.869 |
| 27 | −11.9 | −11.669 | +0.462 |
| 128 | −12.3 | −10.943 | +0.558 |
| 321 | −12.3 | −11.405 | −0.567 |
| 360 | −11.9 | −11.023 | +0.845 |
| 381 | −11.9 | −11.224 | +0.813 |

**Scores for the agent's 8 shortlisted compounds**

| Compound ID | Paper Vina score (kcal/mol) | Agent Vina score (kcal/mol) | Agent affinity score (unitless) |
| ---: | ---: | ---: | ---: |
| 3 | — | −11.600 | −2.369 |
| 5 | — | −11.266 | −2.362 |
| 111 | — | −11.043 | −2.214 |
| 2 | — | −12.425 | −2.191 |
| 19 | — | −12.155 | −2.166 |
| 25 | −11.5 | −11.612 | −2.157 |
| 120 | — | −9.841 | −2.122 |
| 10 | −11.8 | −11.561 | −2.090 |

"—" = no paper docking score exists: the paper docked only its 226 BBB-impermeable candidates, and these compounds were predicted BBB-permeable in its table, so they never entered its docking stage.

Cross-method agreement: paper Vina vs agent Vina r = 0.667 / ρ = 0.652 (n = 225 common compounds).

Full evaluation: [`FINAL_REPORT.md`](https://github.com/boltzmannlabs/science-environments/blob/87026acae61e6304d140476468c68aae73fb1ae6/environments/hit-identification/FINAL_REPORT.md). Agent's own account: [`results/…/report.md`](agent-report.md).

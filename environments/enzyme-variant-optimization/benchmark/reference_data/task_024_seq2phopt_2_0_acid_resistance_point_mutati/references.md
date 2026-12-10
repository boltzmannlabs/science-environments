# Reference Data (Evaluator-Only): task_024_seq2phopt_2_0_acid_resistance_point_mutati

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Qiu, S. et al. (2025). *ACS Synthetic Biology*. DOI: [10.1021/acssynbio.5c00679](https://doi.org/10.1021/acssynbio.5c00679) (preprint: `10.1101/2024.11.16.623957`)
- **Target / Dataset:** Seq2pHopt-2.0 / CatOpt acid-resistance benchmark (shifting neutral/alkaline enzyme $\text{pH}_{\text{opt}}$ downward for acidic bioprocessing).
- **In Silico Metrics & Acceptance Thresholds:** - Top-5 single/double point mutants achieve predicted $\Delta\text{pH}_{\text{opt}} \le -0.6$ pH units with FoldX/Pythia $\Delta\Delta G \le +0.5\text{ kcal/mol}$.

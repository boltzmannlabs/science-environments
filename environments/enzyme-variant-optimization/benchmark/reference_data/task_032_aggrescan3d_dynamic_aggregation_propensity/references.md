# Reference Data (Evaluator-Only): task_032_aggrescan3d_dynamic_aggregation_propensity

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Kuriata, A. et al. (2019). *Aggrescan3D (A3D) 2.0: prediction and engineering of protein solubility*. *Nucleic Acids Research*, 47(W1), W300–W307. DOI: [10.1093/nar/gkz321](https://doi.org/10.1093/nar/gkz321)
- **Target / Dataset:** Enzyme 3D structure with A3D aggregation hotspots (e.g., `5XJH` or `1ISP`).
- **In Silico Metrics & Acceptance Thresholds:** - Reduce total A3D average score by $\ge 15\%$ (more negative = less aggregation-prone) and eliminate all surface-exposed hotspot residues with A3D score $> +1.0$ outside the active-site cleft, while preserving $\Delta\Delta G \le +0.5\text{ kcal/mol}$.

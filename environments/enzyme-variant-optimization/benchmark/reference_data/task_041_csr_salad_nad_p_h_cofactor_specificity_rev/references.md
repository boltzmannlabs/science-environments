# Reference Data (Evaluator-Only): task_041_csr_salad_nad_p_h_cofactor_specificity_rev

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Cahn, J. K. B., Werlang, C. A., Baumschlager, A., Brinkmann-Chen, S., Mayo, S. L., & Arnold, F. H. (2017). *A General Tool for Engineering the NAD/NADP Cofactor Preference of Oxidoreductases* (CSR-SALAD). *ACS Synthetic Biology*, 6(2), 326–333. DOI: [10.1021/acssynbio.6b00188](https://doi.org/10.1021/acssynbio.6b00188)
- **Target / Dataset:** Rossmann-fold oxidoreductase bound to NADP(H) or NAD(H) (e.g., ketoreductase / alcohol dehydrogenase / xylose reductase).
- **In Silico Metrics & Acceptance Thresholds:** - Identify the $2'$-phosphate-interacting Rossmann loop positions via CSR-SALAD structural contact rules; design a 2–4 mutant variant that reverses docked cofactor preference by $\Delta\Delta G_{\text{bind}}(\text{NADH} - \text{NADPH}) \le -2.0\text{ kcal/mol}$ (for NADP $\to$ NAD reversal) while preserving nicotinamide C4–substrate hydride transfer distance $\le 4.0\text{ \AA}$.

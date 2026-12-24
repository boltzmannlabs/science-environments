# Reference Data (Evaluator-Only): task_035_schema_structure_guided_recombination_metr

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Voigt, C. A., Martinez, C., Wang, Z.-G., Mayo, S. L., & Arnold, F. H. (2002). *Nature Structural Biology*, 9, 553–558. DOI: [10.1038/nsb805](https://doi.org/10.1038/nsb805); Heinzelman, P. et al. (2009). *PNAS*, 106(14), 5610–5615. DOI: [10.1073/pnas.0901417106](https://doi.org/10.1073/pnas.0901417106)
- **Target / Dataset:** Homologous fungal cellulase (CBH II) or bacterial P450 (CYP102A1/A2/A3) 3-parent block recombination library.
- **In Silico Metrics & Acceptance Thresholds:** - Optimize 7–8 crossover breakpoints to minimize mean library SCHEMA disruption energy $\langle E \rangle$ while maintaining mean mutational distance $\langle m \rangle \ge 25$ from closest parent; top-20 chimeras achieve $E \le 15$ broken contacts and ESMFold $\text{pLDDT} \ge 80$.

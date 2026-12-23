# Reference Data (Evaluator-Only): task_020_fireprot_2_0_automated_thermostable_mutati

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Musil, M. et al. (2024). *FireProt 2.0: web-based platform for the fully automated design of thermostable proteins*. *Briefings in Bioinformatics*, 25(1), bbad425. DOI: [10.1093/bib/bbad425](https://doi.org/10.1093/bib/bbad425)
- **Target / Dataset:** Haloalkane dehalogenase / model $\alpha/\beta$-hydrolase structure (e.g., `4EB0` or `5XJH`) using combined energy-based + evolutionary-conservation filtering.
- **In Silico Metrics & Acceptance Thresholds:** - Evolutionary conservation filter excludes positions with Shannon entropy $\le$ conservation threshold (100% conserved catalytic/pocket residues excluded); combined multi-point design achieves cumulative $\Delta\Delta G \le -4.0\text{ kcal/mol}$ with $\ge 4$ non-clashing mutations ($\text{min } C\beta\text{–}C\beta \text{ distance} \ge 6.0\text{ \AA}$ between mutated sites).

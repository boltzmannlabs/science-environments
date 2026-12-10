# Reference Data (Evaluator-Only): thermo_equilibrator3_mdf_central_carbon

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Beber et al. (2022), *"eQuilibrator 3.0: a database solution for thermodynamic constant estimation"*, *Nucleic Acids Research* 50(D1), D603–D609, DOI: `10.1093/nar/gkab1106` (with MDF formulation from Noor et al., 2014, *PLOS Comput. Biol.*, DOI: `10.1371/journal.pcbi.1003483`).
- **Target / Dataset:** Central carbon metabolism benchmarks (EMP glycolysis, Entner–Doudoroff pathway, and oxidative pentose phosphate pathway) parameterized via `equilibrator-api` with pH, ionic strength, $\mathrm{Mg}^{2+}$ binding, and full $\Delta_r G'^\circ$ covariance matrix.
- **In Silico Metrics & Acceptance Thresholds:** Exact $\Delta_r G'^\circ$ values within `±0.5 kJ/mol` of eQuilibrator 3.0 reference at $\text{pH}=7.5, I=0.25\text{ M}, \text{pMg}=3.0$; feasible Max-min Driving Force (`MDF > 0 kJ/mol`, EMP glycolysis `>= 1.5 kJ/mol`); correct identification of thermodynamic bottleneck reactions (e.g., aldolase/GAPDH); Monte Carlo covariance-sampled MDF 5th-percentile margin reported.

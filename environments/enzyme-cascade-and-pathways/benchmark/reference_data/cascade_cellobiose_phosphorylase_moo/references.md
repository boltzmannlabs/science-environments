# Reference Data (Evaluator-Only): cascade_cellobiose_phosphorylase_moo

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Sigg, Klimacek & Nidetzky (2024), *"Pushing the boundaries of phosphorylase cascade reaction for cellobiose production I: Kinetic model development"* & *"II: Model-based multiobjective optimization"*, *Biotechnology and Bioengineering* 121(2):580–592 & 566–579, DOIs: `10.1002/bit.28602` (Part I) and `10.1002/bit.28601` (Part II).
- **Target / Dataset:** One-pot two-step disaccharide phosphorylase cascade (sucrose phosphorylase ScP + *Cellulomonas uda* cellobiose phosphorylase CbP) shuttling $\alpha$-D-glucose 1-phosphate (G1P) using substoichiometric inorganic phosphate (`<= 27 mol%` of substrate), including two-site glucose substrate inhibition on CbP and sugar-dependent bulk microviscosity scaling.
- **In Silico Metrics & Acceptance Thresholds:** Cellobiose product titer `>= 100 g·L^-1` (from `<= 600 mM` sucrose/glucose); inorganic phosphate shuttle balance residual `< 1e-6 M`; non-dominated Pareto front (at least `10` feasible points) trading off enzyme utilization efficiency (`g_product / g_enzyme`) vs. space-time yield (`g·L^-1·h^-1`); hypervolume `>= 95%` of reference Pareto front.

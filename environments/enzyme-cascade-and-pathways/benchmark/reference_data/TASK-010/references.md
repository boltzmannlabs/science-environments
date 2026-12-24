# Reference Data (Evaluator-Only): ecgem_pputida_co_utilization_pyruvate

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** *Metabolic Engineering* (2023), *"Engineering of Pseudomonas putida for accelerated co-utilization of glucose and cellobiose yields aerobic overproduction of pyruvate explained by an upgraded metabolic model"*, DOI: `10.1016/j.ymben.2022.10.003`.
- **Target / Dataset:** Protein/enzyme-constrained *Pseudomonas putida* KT2440 GEM simulating simultaneous glucose + cellobiose co-utilization (via heterologous $\beta$-glucosidase / phosphorolytic module) and aerobic pyruvate overflow.
- **In Silico Metrics & Acceptance Thresholds:** Aerobic pyruvate secretion flux (`mmol·gDW^-1·h^-1`) and mass yield (`g_pyruvate / g_substrate`) within `15%` of experimental co-utilization benchmark; glucose and cellobiose uptake fluxes (`mmol·gDW^-1·h^-1`); total proteome allocation constraint satisfied (`<= P_tot`, residual `< 1e-6`); Flux Variability Analysis (FVA) / proteome-shadow-price identification of ED/EMP/pyruvate-node bottlenecks.

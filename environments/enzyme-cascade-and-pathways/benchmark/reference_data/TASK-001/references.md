# Reference Data (Evaluator-Only): cascade_atp_ppk_mvk_bo

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Siedentop et al. (2023), *"Bayesian Optimization for an ATP-Regenerating In Vitro Enzyme Cascade"*, *Catalysts* 13(3), 468, DOI: `10.3390/catal13030468`.
- **Target / Dataset:** Polyphosphate kinase (PPK)-catalyzed ATP production/regeneration loop coupled to mevalonate kinase (MVK) phosphorylation of mevalonate to mevalonate-5-phosphate.
- **In Silico Metrics & Acceptance Thresholds:** Optimized MVK specific activity `>= 10.2 U·mg^-1` (surpassing stoichiometric-ATP reference `8.8 U·mg^-1`); target product conversion `>= 95%`; ATP/ADP/polyP moiety balance residual `< 1e-6 M`; Bayesian optimization budget `<= 16` simulated evaluations to locate optimal enzyme/co-substrate concentrations.

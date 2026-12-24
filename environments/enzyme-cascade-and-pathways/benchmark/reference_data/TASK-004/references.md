# Reference Data (Evaluator-Only): cascade_kred_gdh_microreactor_ode

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Pietrek, Kraut & Dittmeyer (2021), *"Towards a Novel Computer-Aided Optimization of Microreactors: Techno-Economic Evaluation of an Immobilized Enzyme System"*, *Symmetry* 13(3), 524, DOI: `10.3390/sym13030524`.
- **Target / Dataset:** Continuous-flow plug-flow microreactor containing immobilized stereoselective ketoreductase (`Gre2`) coupled with glucose dehydrogenase (`GDH`) for in situ NADPH regeneration from glucose.
- **In Silico Metrics & Acceptance Thresholds:** Steady-state ketone conversion `>= 90%`; NADPH/NADP+ cofactor balance residual `< 1e-6 M` and total turnover number (TTN) `>= 1000`; space-time yield (STY) maximized at target residence time $\tau$; enzyme loading ratio (`Gre2:GDH`) and techno-economic performance (TEP) score within `5%` of reference optimum.

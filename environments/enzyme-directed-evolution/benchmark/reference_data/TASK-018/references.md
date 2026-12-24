# Reference Data (Evaluator-Only): TASK-018

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Groth et al. (2024), *Kermut*, NeurIPS 2024. DOI: [`10.52202/079017-0929`](https://doi.org/10.52202/079017-0929)
- **Target / Dataset:** Multi-enzyme calibration suite spanning 4 ProteinGym enzyme assays (`BLAT_ECOLX_Stiffler_2015`, `AMIE_PSEAE_Wrenbeck_2017`, `TPMT_HUMAN_Matreyek_2018`, `NUD15_HUMAN_Suiter_2020`) on 5-fold splits, with standardized EnzymeML JSON/OMEX metadata export for top-20 selected variants per enzyme.
- **In Silico Metrics & Acceptance Thresholds:** - Macro-averaged ECE across all 4 enzymes $\le 0.07$

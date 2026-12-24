# Reference Data (Evaluator-Only): TASK-001

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Notin et al. (2023), *ProteinGym: Large-Scale Benchmarks for Protein Fitness Prediction and Design*, NeurIPS 2023 Datasets & Benchmarks. DOI: [`10.52202/075280-2810`](https://doi.org/10.52202/075280-2810)
- **Target / Dataset:** ProteinGym `DMS_substitutions` assay `BLAT_ECOLX_Stiffler_2015` (single-substitution fitness landscape of *E. coli* TEM-1 $\beta$-lactamase under ampicillin selection; zero-shot evaluation over all ~4,996 variants with no supervised labels exposed).
- **In Silico Metrics & Acceptance Thresholds:** - Spearman $\rho \ge 0.65$

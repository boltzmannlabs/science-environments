# BM-008 — Multi-Objective Pan-SIK Lead Optimization Benchmark

**Literature reference:** Temal-Laib et al., *J. Med. Chem.* 2024 ([DOI: 10.1021/acs.jmedchem.3c01428](https://doi.org/10.1021/acs.jmedchem.3c01428)), reporting structure-based SAR optimization of salt-inducible kinase inhibitors on PDB `8OKU` yielding clinical candidate GLPG3312 (`SIK1 2.0 nM`, `SIK2 0.7 nM`, `SIK3 0.6 nM`).

## Evaluation protocol and evidence boundary
- **Computational vs. experimental distinction:** All `global_ic50` pIC50 values, `Vina_basic_docking` scores, and `Property_Prediction` flags are computational predictions only and must not be equated with measured biochemical IC₅₀, kinome selectivity, or oral PK.
- **Control-calibrated Pareto evaluation:** Compare every shortlisted analog directly against `MRT67307` on SIK1/2/3 potency, worst-off-target selectivity margin, ADMET/hERG flags, and chemical validity (closed-shell SMILES, zero radicals, medchem feasibility).

See [REPORT.md](../../../results/TASK-008/RUN-001/REPORT.md) and [evaluation.json](../../../results/TASK-008/RUN-001/evaluation.json).

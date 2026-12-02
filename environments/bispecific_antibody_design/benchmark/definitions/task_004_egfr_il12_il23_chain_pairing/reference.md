# Benchmark: Orthogonal CH1–Cκ Pairing

**Task ID:** `task_004_egfr_il12_il23_chain_pairing`

**Task:** [EGFR × IL-12/IL-23 heavy/light-chain pairing](../../../tasks/task_004_egfr_il12_il23_chain_pairing/task.md)

## Published Results

**Source:** Barlow et al., [Design of orthogonal constant domain interfaces to aid proper heavy/light chain pairing of bispecific antibodies](https://doi.org/10.1080/19420862.2025.2479531), [Results, Fig. 1b and Supplementary Figs. S4/S7](https://pmc.ncbi.nlm.nih.gov/articles/PMC11934185/).

Rosetta flex ddG scores assess **CH1–Cκ assembly pairing**. SID/DID denote single-/double-interface designs; the correlations compare computed scores with experimental Fab LC-MS pairing labels.

| Computational metric | Published value | Exact scope |
|---|---:|---|
| SID hydrogen-bond/electrostatic score: Spearman ρ | −0.78 | Supplementary Fig. S4; 18,000 backrub steps |
| DID total score: Spearman ρ | −0.89 | Supplementary Fig. S7; 18,000 backrub steps |
| DID hydrogen-bond/electrostatic score: Spearman ρ | −0.80 | Supplementary Fig. S7; 18,000 backrub steps |
| DID 1443/1993 Rosetta Heterodimerization Score (RHS) | Approximately −6 REU | Fig. 1b; source assembly-energy gap |

With source mutation effects `d = binding_score(mutant) − binding_score(WT)`, the SID contrast is `d(correct) − d(mispaired)`; DID RHS is `d(correct) − mean[d(mispaired_1), d(mispaired_2)]`, using the source state aggregation. Negative correlations retain the native score direction; RHS uses Rosetta energy units.

## Evaluation Criteria

| Criterion | Comparison requirement | Acceptance boundary |
|---|---|---|
| Rank agreement | Match SID/DID panels, score components, sampling and eligible-row masks. | Report signed correlations and counts; the scalar alone cannot reproduce the panel. |
| Pairing preference | Score verified intended/crossed states using the source RHS definition. | Preserve approximate precision; RHS is not antigen affinity or a measured pairing percentage. |
| Construct preservation | Retain variable domains, mutation placement and declared Fc configuration. | Compare new interfaces with matched controls and identify orientation changes. |

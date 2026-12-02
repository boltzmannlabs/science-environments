# Benchmark: EGFR-Arm Optimization in EGFR × MET Bispecifics

**Benchmark ID:** `BM-003`

**Task ID:** `TASK-003`

**Task:** [EGFR × MET arm optimization](../../../tasks/TASK-003-egfr-met-arm-optimization/task.md)

## Published Results

**Source:** Sellmann et al., [Balancing Selectivity and Efficacy of Bispecific EGFR × c-MET Antibodies and Antibody-Drug Conjugates](https://doi.org/10.1074/jbc.M116.753491), [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5122778/).

The table reports **anti-EGFR C225 mutation effects relative to WT**. Computed Rosetta values and experimental assay labels are shown separately, retaining the source-reported kcal/mol units.

| Variant | Rosetta ΔΔGcalc (kcal/mol) | Assay ΔΔGexp (kcal/mol; experimental) |
|---|---:|---:|
| WT C225 | 0.0 | 0.0 |
| C225-L | −0.7 | Not quantifiable |
| C225-M | −0.7 | 1.36 |
| C225-H1 | −2.0 | −0.41 |
| C225-H2 | −0.2 | −0.20 |
| C225-H3 | −0.9 | −0.84 |
| C225-H | −3.2 | −1.75 |

Negative ΔΔG denotes stronger binding relative to WT. Preserve C225-M's predicted/measured sign disagreement and C225-L's unavailable assay label. These values assess the EGFR arm, not MET binding, whole-construct avidity or cell selectivity.

## Evaluation Criteria

| Criterion | Comparison requirement | Acceptance boundary |
|---|---|---|
| Computational reproduction | Match exact C225 mutations, structures and source scoring protocol. | Keep C225 distinct from hu225; alternative predictors retain their own method/units. |
| Assay agreement | Use five finite mutants, or six rows including WT; state the evaluated mask. | C225-L remains missing; newly calculated correlations/MAE are evaluator outputs. |
| Design improvement | Compare permitted variants and controls under the declared attenuation/retention objective. | EGFR-arm improvement does not establish complete bispecific performance. |

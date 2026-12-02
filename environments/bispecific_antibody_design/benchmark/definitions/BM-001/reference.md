# Benchmark: TNF-α × IL-23 Tandem VHH Architecture

**Benchmark ID:** `BM-001`

**Task ID:** `TASK-001`

**Task:** [TNF-α × IL-23 tandem VHH design](../../../tasks/TASK-001-tnf-il23-tandem-vhh-design/task.md)

## Published Results

**Source:** Bai et al., [Design of nanobody-based bispecific constructs by in silico affinity maturation and umbrella sampling simulations](https://doi.org/10.1016/j.csbj.2022.12.021), Tables 4–5; [public full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9822835/).

Table 5 reports umbrella-sampling/PMF-derived binding estimates for complete tandem constructs bound separately to each antigen, in **kcal/mol**.

| Construct | Antigen | Reported ΔGbind (kcal/mol) |
|---|---|---:|
| Bsn1 | IL-23 | −13.5 |
| Bsn3-1 | IL-23 | −15.0 |
| Bsn1 | TNF-α | −14.0 |
| Bsn2 | TNF-α | −13.0 |
| Bsn3-1 | TNF-α | −35.0 |
| Bsn4 | TNF-α | −12.5 |
| Bsn5 | TNF-α | −17.5 |
| Bsn6 | TNF-α | −21.0 |
| Bsn7 | TNF-α | −15.0 |

Bsn3-1 has the most negative TNF-α estimate in this panel. These are nine binary-complex results; they do not quantify simultaneous engagement of both antigens. Construct definitions follow source Table 4.

## Evaluation Criteria

| Criterion | Comparison requirement | Acceptance boundary |
|---|---|---|
| Binding estimate | Match construct, antigen state, PMF definition, sampling and energy convention. | Compare compatible values in kcal/mol; docking or confidence scores are separate endpoints. |
| Architecture | Retain complete tandem connectivity and intended head assignments. | Assess new constructs against recalculated controls for both targets. |
| Evidence | Report uncertainty, convergence and candidate-minus-reference differences. | Published energies are comparison observations, not universal passing thresholds. |

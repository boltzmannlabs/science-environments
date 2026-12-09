# Benchmark: TNF-α × IL-6R Tandem scFv Architecture

**Task ID:** `task_002_tnf_il6r_tandem_scfv_optimization`

**Task:** [TNF-α × IL-6R tandem scFv optimization](../../../tasks/task_002_tnf_il6r_tandem_scfv_optimization/task.md)

## Published Results

**Source:** Heravi et al., [A novel bispecific antibody targeting TNF-α and IL-6 receptor as a potent immunotherapeutic agent for inflammation](https://doi.org/10.1007/s00253-025-13596-x), Results “Molecular dynamics (MD) simulation”, Fig. 3A and Supplementary Table S6.

The study evaluates eight architectures and selects **model #1** for a reported **100 ns** simulation with TNF-α and IL-6R.

| Computational metric | Published value | Source and scope |
|---|---:|---|
| Average trajectory RMSD | 0.73 nm | Fig. 3A; selected model #1 complex |
| MM/GBSA binding-energy estimate | −60 kcal/mol | MD Results / Supplementary Table S6; selected model #1 |

Both values concern the selected model, rather than an eight-architecture average. Exact RMSD selections and MM/GBSA partner grouping must be verified for numerical reproduction. The single energy estimate must not be assigned independently to both heads.

## Evaluation Criteria

| Criterion | Comparison requirement | Acceptance boundary |
|---|---|---|
| Trajectory RMSD | Match molecular state, fitting/measurement atoms and averaging window. | Lower RMSD alone does not establish improved affinity. |
| MM/GBSA | Match component grouping, force field, analysis frames and energy settings. | A changed partition or method requires a separately labeled baseline. |
| Architecture comparison | Evaluate complete constructs and controls under matched conditions. | Keep source results, new computations and experimental endpoints distinct. |

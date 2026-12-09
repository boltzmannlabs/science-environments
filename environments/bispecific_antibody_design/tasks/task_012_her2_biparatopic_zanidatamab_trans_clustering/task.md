# Task: task_012_her2_biparatopic_zanidatamab_trans_clustering

**HER2 Biparatopic Bispecific (Zanidatamab) Trans-Binding and Receptor Clustering Geometry**

## Description

Model *cis* (intramolecular on one HER2) versus *trans* (intermolecular across two adjacent HER2 molecules) binding geometries for the biparatopic anti-HER2 bispecific zanidatamab (Domain IV trastuzumab-like arm + Domain II pertuzumab-like arm) and benchmark structural lattice clustering against cryo-EM data (EMD-29044).

## Target

**Targets:** Human HER2 ectodomain (Domain II + Domain IV)\
**Format:** Asymmetric biparatopic Fab–scFv–Fc (Zanidatamab / Azymetric format)\
**Primary Reference / Dataset:** Weisser, Sanches, Escobar-Cabrera et al., *Nature Communications* 14:1394 (2023); Cryo-EM **EMD-29044**\
**Objective:** Predict why biparatopic geometry enforces *trans* receptor crosslinking, large HER2 clustering, internalization and C1q/CDC hexamerization

## Starting Inputs

- Load HER2 ectodomain complexes with Domain IV (trastuzumab, 1N8Z) and Domain II (pertuzumab, 1S78) binders plus zanidatamab Fab–scFv–Fc geometry.

## Design Constraints

- Test both *cis* (single HER2) and *trans* (bridged HER2 dimer/chain) conformations under realistic hinge/arm span constraints.
- Keep EMD-29044 cryo-EM map held out until structural models are frozen.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Cis vs. trans feasibility | Minimum Fab-to-scFv span required for cis (infeasible/strained) vs. trans (clash-free) bridging (A) | Quantifies geometric driving force for trans clustering. |
| Cryo-EM agreement | Structural fit / C-alpha RMSD (A) against EMD-29044 HER2-zanidatamab complex | Evaluated post-freeze. |
| Lattice clustering | Steric compatibility for extended [HER2–bsAb]_n chain propagation (0 clashes) | Correlates with receptor internalization & CDC. |

Source references: Weisser, Sanches, Escobar-Cabrera et al., *Nature Communications* 14:1394 (2023); Cryo-EM EMD-29044.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_012_her2_biparatopic_zanidatamab_trans_clustering/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_012_her2_biparatopic_zanidatamab_trans_clustering/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_012_her2_biparatopic_zanidatamab_trans_clustering/<run_id>/` and configuration under `config/tasks/task_012_her2_biparatopic_zanidatamab_trans_clustering/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_012_her2_biparatopic_zanidatamab_trans_clustering`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_012_her2_biparatopic_zanidatamab_trans_clustering/reference.md)
- [Execution records](../../runs/task_012_her2_biparatopic_zanidatamab_trans_clustering/)

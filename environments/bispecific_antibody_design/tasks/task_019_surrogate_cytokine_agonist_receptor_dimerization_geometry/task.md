# Task: task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry

**Surrogate Cytokine Agonist Bispecific / Trispecific Receptor-Dimerization Geometry (IL-2Rβ/γc/CD25)**

## Description

Design and evaluate the spatial geometry (binder orientation, hinge flexibility, and epitope pairing) of a surrogate-cytokine bispecific/trispecific agonist targeting IL-2R subunits (CD122/IL-2Rβ, CD132/γc, and optionally CD25/IL-2Rα) to recapitulate native cytokine-induced receptor dimerization distance and tilt angle for selective Treg activation.

## Target

**Targets:** Human IL-2R trimeric complex (CD25 / CD122 / CD132)\
**Format:** Geometry-optimized bispecific/trispecific IgG-VHH or Fab-VHH receptor agonist\
**Primary Reference / Dataset:** Vlykhopiy et al. (*Nature Communications* 2026, Treg-selective IL-2R trispecific agonist) + native IL-2–IL-2R crystal complex (PDB 2B5I)\
**Objective:** Match native cytokine-induced transmembrane-anchor proximity and orientation to trigger selective STAT5 signaling

## Starting Inputs

- Load native IL-2–CD25–CD122–CD132 ternary structure (PDB 2B5I) and candidate anti-CD122, anti-CD132, anti-CD25 binder complexes.

## Design Constraints

- Compute inter-subunit C-terminal/membrane-proximal distance (d_TM) and relative receptor tilt angle against PDB 2B5I.
- Evaluate trimeric (CD25+CD122+CD132 Treg) versus dimeric (CD122+CD132 NK/CD8+ T-cell) avidity selectivity.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Agonist geometry match | |d_TM(designed) - d_TM(native IL-2R)| (A) and receptor orientation angle deviation (deg) | Closer match to PDB 2B5I predicts productive JAK/STAT signaling. |
| Treg selectivity | Predicted trimeric-vs-dimeric avidity selectivity ratio (CD25-high vs. CD25-null) | Quantifies selective Treg activation over effector T/NK cells. |
| Ternary stability | Zero steric clash in quaternary agonist–receptor assembly & complex ipTM | Verified across structural ensemble. |

Source references: Vlykhopiy et al., *Nature Communications* (2026); Wang et al., *Science* 310:1159 (2005, PDB 2B5I).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry/<run_id>/` and configuration under `config/tasks/task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry/reference.md)
- [Execution records](../../runs/task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry/)

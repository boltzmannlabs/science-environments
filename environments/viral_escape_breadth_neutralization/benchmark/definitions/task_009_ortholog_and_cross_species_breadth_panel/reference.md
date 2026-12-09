# Benchmark: Species Cross-Reactivity Engineering (Human / Cyno / Mouse Orthologs)

**Task ID:** `task_009_ortholog_and_cross_species_breadth_panel`

**Task:** [Species Cross-Reactivity Engineering (Human / Cyno / Mouse Orthologs)](../../../tasks/task_009_ortholog_and_cross_species_breadth_panel/task.md)

## Target and Published Comparison Scope

**Domain context:** Translational species cross-reactivity & paralog selectivity. **Endpoint:** Positive-panel retention (human + cyno/mouse) + negative-panel rejection (human paralog).

**Published dataset / anchor scope:** Curated therapeutic target ortholog/paralog complex panels (SAbDab / UniProt).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** `research/antibody_design/research-notes.md` (specificity/breadth axis); SAbDab ortholog panels.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Translational GLP tox rule | Species match | Typically requires <=10-fold Kd difference between human and cynomolgus ortholog |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_009_ortholog_and_cross_species_breadth_panel/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Declare exact UniProt accession and isoform for every ortholog and paralog.

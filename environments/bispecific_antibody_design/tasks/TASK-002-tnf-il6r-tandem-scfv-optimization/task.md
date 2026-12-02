# TASK-002 — TNF-α × IL-6R Tandem scFv Optimization

## Metadata

- Task ID: TASK-002
- Environment: bispecific_antibody_design
- Status: planned

## Description

Optimize TNF-α × IL-6R tandem-scFv architecture while preserving parental recognition domains. Reconstruct the source panel, model/dock its constructs and assess the selected reference complex with trajectory and MM/GBSA measurements.

## Target

**Targets:** Human TNF-α and IL-6Rα\
**Binding Components:** Adalimumab- and tocilizumab-derived variable domains\
**Format:** Tandem scFv\
**Reference Panel:** Eight architectures; model #1 supplies the numerical simulation references

## Design Constraints

- Verify complete sequences, VH/VL order, tags, chain/head maps and source model codes. Recover exact intra-scFv linkers, (G4S)3 or (G2S)4, and the G4S inter-scFv linker.
- Verify target/epitope references [3WD5](https://www.rcsb.org/structure/3WD5), [1N26](https://www.rcsb.org/structure/1N26) and [8J6F](https://www.rcsb.org/structure/8J6F), including chain and receptor context.
- Retain all eight identities and parental variable domains in reference/architecture-only modes. New arm sequences require a separately declared extension.
- Reproduce model #1's source 100 ns calculation; predeclare additional simulation selection, replicas and analysis windows. Verify RMSD fitting/measurement atoms and the MM/GBSA partner partition before numerical comparison.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
|---|---|---|
| Structural trajectory | RMSD; supporting Rg time series | Match atoms, fitting reference and averaging window; report uncertainty. |
| Binding-energy estimate | MM/GBSA total and components | Preserve component grouping, force-field/topology settings and analyzed frames. |
| Architecture compatibility | Per-head contacts, clashes, connectivity and target access | Assess the complete construct and identify each evaluated state. |
| Design comparison | Candidate–reference differences | Use matched controls; lower RMSD alone does not establish affinity improvement. |

Published values and detailed protocol: [task benchmark](../../benchmark/definitions/TASK-002-tnf-il6r-tandem-scfv-optimization/reference.md). Source: [Heravi et al., Fig. 3 and Supplementary Table S6](https://doi.org/10.1007/s00253-025-13596-x).

## Expected Output

**Format:** `bispecific_assessment_bundle`\
**Directory:** `results/TASK-002-tnf-il6r-tandem-scfv-optimization/<RUN-ID>/`

- Eight-architecture inventory, complete sequences, `candidates.csv`, `metrics.csv` and modeled complexes.
- `benchmark_comparison.csv`, `REPORT.md` and `provenance.json`, identifying modeled, docked and simulated states.
- Topology/atom-group maps, native trajectories, RMSD/Rg time series and MM/GBSA outputs.

## Important Instructions

- Freeze outputs before comparison and assess new architectures against recalculated controls.
- Keep the source MM/GBSA estimate intact; do not assign it independently to each head. Separate static geometry, trajectory observations and experimental endpoints.
- Report unresolved selections, protocol differences and incomplete calculations. Preserve settings, hashes, code and logs using the shared [run contract](../../runs/README.md).

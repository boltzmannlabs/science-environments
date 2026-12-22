# TASK-001 — TNF-α × IL-23 Tandem VHH Design

## Metadata

- Task ID: TASK-001
- Environment: bispecific_antibody_design
- Status: planned

## Description

Optimize domain order and linker architecture for a TNF-α × IL-23 tandem VHH. Reconstruct the published panel, model complete constructs and compare their binary binding PMFs under matched conditions.

## Target

**Targets:** Human TNF-α and IL-23\
**Binding Components:** Anti-TNF VHH2 and anti-IL-23 37D5\
**Format:** Two linked VHH domains\
**Reference Panel:** Bsn1, Bsn2, Bsn3-1, Bsn4, Bsn5, Bsn6 and Bsn7

## Design Constraints

- Verify complete sequences, antigen assemblies, chain/head maps, tags and linkers. Starting references include [5M2J](https://www.rcsb.org/structure/5M2J) and [4GRW](https://www.rcsb.org/structure/4GRW).
- Preserve source-mapped VHH2 E50M/T53F and 37D5 Y31W/Y108W substitutions. Recover exact architecture definitions from source Table 4; retain Bsn2's reported linker spelling and distinguish Bsn3-1 from Bsn3-3.
- Evaluate all nine benchmark construct–antigen pairs using complete tandems. Missing source IL-23 combinations remain unavailable.
- New architecture variants may change declared linkers/domain order while protecting recognition domains. New arm sequences require a separately declared extension; assess every new construct with both targets.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
|---|---|---|
| Binary binding | PMF-derived ΔGbind | Match molecular state, reaction coordinate, energy zero, corrections and sign convention. |
| Sampling | Window overlap, convergence and uncertainty | Retain pulling/window settings, histograms and native trajectories. |
| Construct integrity | Connectivity, clashes and head-specific target access | Evaluate the complete tandem. |
| Joint geometry | Ternary contacts and clashes, if calculated | Report separately from binary binding estimates. |

Published values and detailed protocol: [task benchmark](../../benchmark/definitions/TASK-001-tnf-il23-tandem-vhh-design/reference.md). Source: [Bai et al., Tables 4–5](https://doi.org/10.1016/j.csbj.2022.12.021).

## Expected Output

**Format:** `bispecific_assessment_bundle`\
**Directory:** `results/TASK-001-tnf-il23-tandem-vhh-design/<RUN-ID>/`

- Complete `sequences.fasta`, `candidates.csv`, `metrics.csv` and structural/domain maps.
- `benchmark_comparison.csv`, `REPORT.md` and `provenance.json`, with all nine pair outcomes and candidate/control differences.
- Native PMFs, histograms, trajectories and sampling/uncertainty records; preserve new-design lineage.

## Important Instructions

- Freeze scores before benchmark comparison; compare new designs with recalculated matched controls.
- Keep published values, computed results and experimental labels distinct. Incomplete mandatory calculations remain partial; binary evidence alone does not establish simultaneous binding.
- Record missing inputs or changed protocols explicitly. Preserve settings, hashes, code and logs using the shared [run contract](../../runs/README.md).

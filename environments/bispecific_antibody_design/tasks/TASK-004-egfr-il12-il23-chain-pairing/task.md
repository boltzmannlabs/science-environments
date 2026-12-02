# TASK-004 — EGFR × IL-12/IL-23 Chain Pairing

## Metadata

- Task ID: TASK-004
- Environment: bispecific_antibody_design
- Status: planned

## Description

Engineer orthogonal CH1–Cκ interfaces for an EGFR × IL-12/IL-23 bispecific. Score intended and crossed heavy/light pairings, then compare assembly predictions with the source pairing measurements.

## Target

**Specificities:** Human EGFR and shared IL-12/IL-23 p40 (IL12B)\
**Variable Domains:** Panitumumab and ustekinumab\
**Design Region:** CH1–Cκ constant-domain interfaces\
**Reference Panel:** Source single-interface (SID) and double-interface (DID) designs, including 1443/1993

## Design Constraints

- Verify complete source mutations, numbering, domain maps and scoring templates, including [1FVD](https://www.rcsb.org/structure/1FVD). Protect variable frameworks/CDRs and preserve the declared Fc knob/hole configuration.
- Preserve mutation-set placement on each Fab; treat swapped orientations separately. Include intended A/A and B/B plus crossed A/B and B/A interfaces.
- Reconstruct the source SID/DID panels before evaluating new constant-interface designs. Freeze scores before joining LC-MS labels.
- Use [9MFN](https://www.rcsb.org/structure/9MFN) and [9MI7](https://www.rcsb.org/structure/9MI7) as held-out structural references only when they were not design inputs.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
|---|---|---|
| Pairing preference | Source RHS and intended/crossed-state scores | Verify state aggregation, units and sign; retain individual scores. |
| Interface stability | Design-minus-WT interface scores | Assess separately from pairing preference. |
| Rank agreement | Signed Spearman ρ versus LC-MS labels | Match SID/DID panels, score components, sampling, orientation and eligible counts. |
| Design preservation | Protected-sequence and full-Fab checks | Retain parental recognition domains and assembly context. |

Published values, RHS equation and detailed protocol: [task benchmark](../../benchmark/definitions/TASK-004-egfr-il12-il23-chain-pairing/reference.md). Source: [Barlow et al.](https://doi.org/10.1080/19420862.2025.2479531).

## Expected Output

**Format:** `bispecific_pairing_design_bundle`\
**Directory:** `results/TASK-004-egfr-il12-il23-chain-pairing/<RUN-ID>/`

- `pairing_states.csv`, source-panel predictions, component/mutation maps, `candidates.csv`, `metrics.csv` and native scores/models.
- `benchmark_comparison.csv`, frozen rankings, `REPORT.md` and `provenance.json`.
- Separately identified assay labels, eligible-row masks and production context.

## Important Instructions

- Account for all declared states/panel members; retain failures and approximate source precision. A quoted correlation alone does not reproduce the benchmark.
- Pairing energies do not provide measured assembly percentages or antigen affinity. Common-light-chain generation is a distinct architecture extension.
- Compare new interfaces with matched controls and report missing inputs/protocol differences. Preserve settings, hashes, code and logs using the shared [run contract](../../runs/README.md).

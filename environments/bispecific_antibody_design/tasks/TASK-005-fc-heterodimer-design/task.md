# TASK-005 — Fc Heterodimer Design

## Metadata

- Task ID: TASK-005
- Environment: bispecific_antibody_design
- Status: planned

## Description

Engineer an Fc CH3 interface that favors the intended AB heterodimer over AA and BB homodimers. Reconstruct reference designs and assess relaxed competing states. Compare models with crystals only for explicitly mapped, source-matched pairs.

## Target

**Target:** IgG1 Fc CH3 assembly interface\
**Template:** Verified source Fc structure, including [1L6X](https://www.rcsb.org/structure/1L6X)\
**Reference Designs:** 7.8, 11.2, 20.8 and 20.8.34 are mapped examples; the benchmark distinguishes them from the source aggregate panels\
**Objective:** Assembly specificity supporting an IgG-like bispecific

## Design Constraints

- Recover chain-specific mutations, numbering, exact design/crystal pairs and crystallization-specific edits. Protect non-design regions and recognition components.
- Assess AB, AA and BB for each design. Repack/redock competitors and retain negative-state provenance; fixed-backbone clashes alone cannot establish specificity.
- Use the source's 60-residue interface and backbone-heavy-atom selection. Recover the exact source RMSD comparison set and separate nine-structure/20-mutation sidechain subset; the four named examples do not define either aggregate population.
- Freeze design/model selection before held-out crystal comparison. Reused design templates support reconstruction rather than blind structural evaluation.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
|---|---|---|
| Interface agreement | Per-pair RMSD, range and mean | Match the source atom mapping, alignment and eligible structural population. |
| Sidechain recovery | χ1/χ2 recovery within 20° | Use the exact mutation subset, denominator and symmetry/periodicity convention. |
| Assembly preference | AB versus relaxed AA/BB scores | Preserve state identities and the declared fitness/sign definition. |
| Design integrity | Protected residues, chain asymmetry and structural context | Keep assembly predictions separate from binding and production yield. |

Published values and detailed protocol: [task benchmark](../../benchmark/definitions/TASK-005-fc-heterodimer-design/reference.md). Source: [Leaver-Fay et al.](https://doi.org/10.1016/j.str.2016.02.013).

## Expected Output

**Format:** `bispecific_fc_design_bundle`\
**Directory:** `results/TASK-005-fc-heterodimer-design/<RUN-ID>/`

- Chain-specific sequences/mutations, `assembly_states.csv`, negative-state records, `candidates.csv`, `metrics.csv` and all evaluated models/native scores.
- Structural/atom maps, per-pair comparisons and sidechain-recovery records where references are available.
- `benchmark_comparison.csv`, `REPORT.md` and `provenance.json`, with matched controls, exclusions and limitations.

## Important Instructions

- Keep reference reconstruction and new interface design distinct; account for required states and preserve failed designs.
- New sequences need suitable experimental reference structures for model/crystal RMSD. Favorable energy gaps do not establish measured assembly purity.
- Report missing pairs/selections and incomplete calculations explicitly. Preserve settings, hashes, code and logs using the shared [run contract](../../runs/README.md).

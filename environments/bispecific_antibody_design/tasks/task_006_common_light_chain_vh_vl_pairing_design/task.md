# Task: task_006_common_light_chain_vh_vl_pairing_design

**AI-Guided Common Light Chain (cLC) Design for Manufacturable Bispecifics**

## Description

Design and evaluate a single common light chain (cLC) capable of stably pairing with two distinct heavy chains (VH1 and VH2) while retaining dual-antigen binding affinity and eliminating heavy-light chain mispairing.

## Target

**Targets:** Human Coagulation Factor IXa × Factor X (Emicizumab cLC) & Human EGFR × HER3 (Duligotuzumab / Zenocutuzumab cLC)\
**Reference Constructs & Structures:** Emicizumab ([PDB 7B7I](https://www.rcsb.org/structure/7B7I)) + AI-guided common light chain benchmark (bioRxiv, Oct 2025)\
**Format:** Asymmetric IgG-like bispecific with shared common light chain (VH1+VL, VH2+VL)\
**Objective:** Optimize shared VL framework/CDR-L positions to preserve both VH1–VL and VH2–VL packing and dual-antigen interfaces

## Starting Inputs

- Load parental VH1/VL1 and VH2/VL2 sequences, antigen structures, and IMGT numbering maps.
- Identify non-cognate VH–VL interface steric clashes and Vernier-zone contacts before editing.

## Design Constraints

- Produce a single identical VL sequence paired with both VH1 and VH2; preserve canonical IMGT framework cysteines (C23, C104).
- Do not mutate declared heavy-chain antigen-contacting hotspot residues unless explicitly permitted.
- Freeze candidate rankings before comparing against held-out purity/binding references.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Dual VH–VL interface packing | VH1–VL and VH2–VL interface ddG (Rosetta/FoldX) and AF3/Boltz-2 ipTM / pAE | Both arms must pass independently (min-arm score). |
| Antigen binding retention | Predicted ddG_bind(Antigen 1) and ddG_bind(Antigen 2) vs. parental Fabs | Report both arms separately; flag >1.0 kcal/mol loss. |
| CDR backbone preservation | CDR-H1/2/3 and CDR-L1/2/3 C-alpha RMSD (<1.0 A vs. parental Fabs) | Measured after framework superposition. |

Source references: *AI-guided design of common light chains to enable manufacturable bispecific antibodies* (bioRxiv, Oct 2025); Sampei et al. (*PLOS ONE* 2013, emicizumab cLC).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_006_common_light_chain_vh_vl_pairing_design/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_006_common_light_chain_vh_vl_pairing_design/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_006_common_light_chain_vh_vl_pairing_design/<run_id>/` and configuration under `config/tasks/task_006_common_light_chain_vh_vl_pairing_design/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_006_common_light_chain_vh_vl_pairing_design`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_006_common_light_chain_vh_vl_pairing_design/reference.md)
- [Execution records](../../runs/task_006_common_light_chain_vh_vl_pairing_design/)

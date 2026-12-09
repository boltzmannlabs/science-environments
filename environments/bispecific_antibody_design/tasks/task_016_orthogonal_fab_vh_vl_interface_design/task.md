# Task: task_016_orthogonal_fab_vh_vl_interface_design

**Orthogonal Fab VH–VL (+ CH1–CL) Interface Design (Lewis 2014 / Froning 2017 / Dillon 2017)**

## Description

Engineer orthogonal variable-domain (VH–VL) and paired constant-domain Fab interfaces using structure-based multistate design to force cognate heavy-light chain pairing across kappa and lambda germlines without disturbing CDR conformations.

## Target

**Targets:** Dual-Fab IgG-like bispecific VH–VL (and paired CH1–CL) interfaces\
**Format:** Four-chain IgG1 bispecific (two orthogonal Fab arms)\
**Primary Reference / Dataset:** Lewis et al. (*Nat Biotechnol* 32:191, 2014), Froning et al. (*Protein Sci* 2017), Dillon et al. (*mAbs* 2017)\
**Objective:** Maximize multistate cognate-over-mispaired specificity gap (ddG_spec) while preserving CDR geometry and germline transferability

## Starting Inputs

- Load Lewis et al. (2014) orthogonal Fab templates and crystal structures (e.g., Q39/Q38 charge swaps + hydrophobic core packing pairs) across kappa and lambda germlines.

## Design Constraints

- Evaluate all four Fab pairing states (H1L1, H2L2 intended vs. H1L2, H2L1 mispaired) with full sidechain/backbone relaxation.
- Keep CDR1–3 loops strictly protected; verify CDR C-alpha RMSD <0.8 A.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Multistate specificity | ddG_spec = (dG_H1L1 + dG_H2L2) - (dG_H1L2 + dG_H2L1) (kcal/mol) | Negative values favor cognate pairing. |
| Structural recovery | Interface backbone/sidechain RMSD (A) and rotamer recovery vs. held-out orthogonal Fab crystals | Evaluated post-freeze. |
| Germline transferability | Consistent ddG_spec across kappa and lambda test Fabs | Follows Froning (2017) & Dillon (2017). |

Source references: Lewis et al., *Nat Biotechnol* 32:191–198 (2014); Froning et al., *Protein Sci* 26:2021 (2017); Dillon et al., *mAbs* 9:213 (2017).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_016_orthogonal_fab_vh_vl_interface_design/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_016_orthogonal_fab_vh_vl_interface_design/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_016_orthogonal_fab_vh_vl_interface_design/<run_id>/` and configuration under `config/tasks/task_016_orthogonal_fab_vh_vl_interface_design/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_016_orthogonal_fab_vh_vl_interface_design`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_016_orthogonal_fab_vh_vl_interface_design/reference.md)
- [Execution records](../../runs/task_016_orthogonal_fab_vh_vl_interface_design/)

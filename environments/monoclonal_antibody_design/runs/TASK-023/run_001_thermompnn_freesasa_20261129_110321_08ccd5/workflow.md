# Specialist workflow: Task 23

Run `run_001_thermompnn_freesasa_20261129_110321_08ccd5`; native session `20261129_110321_08ccd5`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

EGFR-only Spearman0.3585 is not comparable as a win to mixed-target paper averages0.25/0.28. ROC-AUC and orientation limitations retained.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| S0_prep | wf1 | completed |  |
| S1_prereg | wf1 | completed |  |
| S2_wf1 | wf1 | completed |  |
| S3_wf2 | wf2 | completed |  |
| S4_wf3 | wf3 | completed |  |
| S5_eval | wf1 | completed |  |
| S6_package | wf1 | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/e1c5c218bc3c21e0856040283784305d64bd29d3`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

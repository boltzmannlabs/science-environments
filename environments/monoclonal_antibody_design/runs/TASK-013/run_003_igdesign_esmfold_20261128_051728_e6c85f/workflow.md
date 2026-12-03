# Specialist workflow: Task 13

Run `run_003_igdesign_esmfold_20261128_051728_e6c85f`; native session `20261128_051728_e6c85f`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Structural RMSD is candidate versus predicted native, while source rows are native versus crystal. No comparable baseline improvement established.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| R0_inputs | wf_report | completed |  |
| R1_hcdr3 | wf_report | completed |  |
| R2_hcdr123 | wf_report | completed |  |
| R3_aar | wf_report | completed |  |
| R4_struct | wf_report | completed |  |
| R5_scrmsd | wf_report | completed |  |
| R6_report | wf_report | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/9eb40e7e58788a8ed7ed468df62f509eac8e024e`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

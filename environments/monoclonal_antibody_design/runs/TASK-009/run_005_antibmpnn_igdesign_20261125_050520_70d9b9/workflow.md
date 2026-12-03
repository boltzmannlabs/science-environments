# Specialist workflow: Task 9

Run `run_005_antibmpnn_igdesign_20261125_050520_70d9b9`; native session `20261125_050520_70d9b9`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

All15 candidates worse than matched reference on every reported directional complex score (ipTM, pTM, complex pLDDT and available PDE).

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| S1_verify_inputs | wf_trem2_consolidated_matched | completed |  |
| S2_collect_verified | wf_trem2_consolidated_matched | completed |  |
| S3_matched_benchmark | wf_trem2_consolidated_matched | completed |  |
| S4_emit_bundle | wf_trem2_consolidated_matched | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/5d6af6c87352d0a2e41fc84dd7a710a77da63342`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

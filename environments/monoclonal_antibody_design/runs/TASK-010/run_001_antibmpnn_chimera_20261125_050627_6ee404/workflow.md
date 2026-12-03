# Specialist workflow: Task 10

Run `run_001_antibmpnn_chimera_20261125_050627_6ee404`; native session `20261125_050627_6ee404`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

No matched case-level MEAN/RAAD baseline. Fixed-native-backbone structural perfection is inherited geometry, not an independent prediction win.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| ST0_inputs_verify | WF_PROSPECTIVE_4G6J | completed |  |
| ST1_generate | WF_PROSPECTIVE_4G6J | completed |  |
| ST2_freeze_rank | WF_PROSPECTIVE_4G6J | failed | ST2_freeze_rank_v2 |
| ST2_freeze_rank_v2 | WF_PROSPECTIVE_4G6J | completed |  |
| ST3_evaluate | WF_PROSPECTIVE_4G6J | completed |  |
| ST4_bundle | WF_PROSPECTIVE_4G6J | failed | ST4_bundle_fix |
| ST4_bundle_fix | WF_PROSPECTIVE_4G6J | completed |  |
| ST5_findings | WF_SHARED_FINDINGS | failed | ST5_findings_v2 |
| ST5_findings_v2 | WF_SHARED_FINDINGS | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/d1c783d7fff2e07c9d1d8e91d74decae436f44a6`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

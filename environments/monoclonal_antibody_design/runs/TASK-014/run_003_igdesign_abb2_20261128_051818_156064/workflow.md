# Specialist workflow: Task 14

Run `run_003_igdesign_abb2_20261128_051818_156064`; native session `20261128_051818_156064`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Same experimental 6HHC and framework alignment. Reselected existing-pool variant; current ABB3 panel does not improve native whole-Fv RMSD.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| C_ABB2_ADDENDUM | ALT_EVAL_6HHC | completed |  |
| C_ABB3_REUSE | ALT_EVAL_6HHC | completed |  |
| C_ARM_A_REUSE | ALT_A_RESELECT | completed |  |
| C_ARM_B_REUSE | ALT_B_PARENTAWARE | completed |  |
| C_BUNDLE_V2 | ALT_EVAL_6HHC | completed |  |
| C_PREP | ALT_EVAL_6HHC | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/004dd358e6690b7c2f5873ee9c6f3bbf53789cb3`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

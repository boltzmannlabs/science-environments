# Specialist workflow: Task 20

Run `run_001_progen2_esm2_20261129_110256_917dfe`; native session `20261129_110256_917dfe`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

ProGen2-Small favorable-oriented r/rho/tau0.31804/0.38634/0.26376 below published0.56160/0.44928/0.30745. ESM2 second arm is not a published benchmark reproduction.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| EVAL_LABELS_v3 | G1_progen2_small | completed |  |
| FREEZE_RANK | G1_progen2_small | completed |  |
| PACKAGE_G2_v3 | G2_esm2_150m | completed |  |
| SCORE_G1 | G1_progen2_small | completed |  |
| SCORE_G2 | G2_esm2_150m | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/d3ac0de8865a631b32369353abf9f3a2816f0a7a`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

# Specialist workflow: Task 11

Run `run_002_abb2_20261124_111938_b27932`; native session `20261124_111938_b27932`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Exact IL-17A objective blocked; available structure6PPG contains IL-17F. Positive-control qualification is not a target-compliant candidate win.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| S_matched_scrmsd_v1 | wf_matched_predictor | blocked | S_matched_scrmsd_v2 |
| S_matched_scrmsd_v2 | wf_matched_predictor | blocked | S_matched_scrmsd_v3 |
| S_matched_scrmsd_v3 | wf_matched_predictor | completed |  |
| S_package_v2 | wf_matched_predictor | completed |  |
| S_predictor_qualify_v1 | wf_matched_predictor | blocked | S_package_v2 |
| S_scope_erratum_v1 | wf_scope_reconciliation | completed |  |
| S_target_blocker_v1 | wf_target_blocker | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/b91e78b3222c7b1308da7787f87cb4165f0037e8`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

# Specialist workflow: Task 17

Run `run_001_igdesign_20261128_052008_e63d41`; native session `20261128_052008_e63d41`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Matched local AF2-multimer native control; published ABB2/ABB3/ESMFold rows remain different-protocol context.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| BUNDLE | wf_hcdr3_only | blocked | BUNDLE_canonical |
| BUNDLE_canonical | wf_hcdr3_only | blocked | BUNDLE_canonical_final |
| BUNDLE_canonical_final | wf_hcdr3_only | blocked | BUNDLE_final_docs |
| BUNDLE_corrected | wf_hcdr3_only | blocked | BUNDLE_canonical_final |
| BUNDLE_final_docs | wf_hcdr3_only | completed |  |
| EVAL_AAR | wf_hcdr3_only | failed | EVAL_AAR_manual |
| EVAL_AAR_manual | wf_hcdr3_only | completed |  |
| GEN_HCDR123 | wf_hcdr123 | blocked | GEN_HCDR123_manual |
| GEN_HCDR123_manual | wf_hcdr123 | completed |  |
| GEN_HCDR3 | wf_hcdr3_only | blocked | GEN_HCDR3_manual |
| GEN_HCDR3_manual | wf_hcdr3_only | completed |  |
| PREP | wf_hcdr3_only | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/4eacafa73473e9bcba0f3c4680b70d2f1b392f76`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

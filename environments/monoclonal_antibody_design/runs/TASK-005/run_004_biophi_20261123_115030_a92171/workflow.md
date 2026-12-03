# Specialist workflow: Task 5

Run `run_004_biophi_20261123_115030_a92171`; native session `20261123_115030_a92171`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Same OASis execution/database and parent CTRL-REF. Humanness descriptor only; paper MD/glycan quantities are non-comparable.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| BM05-01 | wf-recovery-bm05 | completed |  |
| BM05-02 | wf-recovery-bm05 | completed |  |
| BM05-03 | wf-recovery-bm05 | completed |  |
| BM05-04 | wf-recovery-bm05 | completed |  |
| COORD-ACQ | wf-recovery-bm05 | completed |  |
| FINAL-REVIEW | wf-recovery-bm05 | blocked | FINAL-REVIEW-v2 |
| FINAL-REVIEW-v2 | wf-recovery-bm05 | completed |  |
| PREP-GATE | wf-recovery-bm05 | completed |  |
| accessibility | wf-recovery-bm05 | completed |  |
| benchmark_comparison | wf-recovery-bm05 | completed |  |
| benchmark_recovery | wf-recovery-bm05 | completed |  |
| comparability_labels | wf-recovery-bm05 | completed |  |
| design | wf-recovery-bm05 | completed |  |
| evaluation | wf-recovery-bm05 | completed |  |
| input_preparation | wf-recovery-bm05 | completed |  |
| interpretation | wf-recovery-bm05 | completed |  |
| matched_local_comparison | wf-recovery-bm05 | completed |  |
| paper_comparison | wf-recovery-bm05 | completed |  |
| result_review | wf-recovery-bm05 | blocked | result_review-v2 |
| result_review-v2 | wf-recovery-bm05 | completed |  |
| sequence_quality | wf-recovery-bm05 | completed |  |
| stability | wf-recovery-bm05 | completed |  |
| structure_prep | wf-recovery-bm05 | completed |  |
| tool_selection | wf-recovery-bm05 | completed |  |
| verification | wf-recovery-bm05 | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/a302712a8e2b87ebb211fa5368716d7b4dde2603`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

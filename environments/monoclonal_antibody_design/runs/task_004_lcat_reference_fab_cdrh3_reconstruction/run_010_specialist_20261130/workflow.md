# Specialist workflow: Task 4

Run `run_010_specialist_20261130`; native session `20261123_115029_bbbb5c`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

No win: AAR 0.2665 (max0.3158) below source aggregate0.4234; all new full-atom structures failed geometry. Aggregate not a matched per-case comparator.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| r-s0-intake-v2 | WF4-A-recovery | completed |  |
| r-s1-injection-v2 | WF4-A-recovery | completed |  |
| r-s2-codesign-v2 | WF4-A-recovery | completed |  |
| r-s2-fold-v2 | WF4-A-recovery | completed |  |
| r-s3-identity-v2 | WF4-A-recovery | completed |  |
| r-s4-endpoints-v2 | WF4-A-recovery | completed |  |
| r-s5-package-v2 | WF4-A-recovery | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `inputs/execution_records/tool_details.json`. Run-specific scripts are in `code/`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

# Specialist workflow: Task 18

Run `run_001_iggm_20261128_052016_87d8b1`; native session `20261128_052016_87d8b1`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

All10 candidates fail native-CDR-length eligibility; single-case numbers cannot establish a win over IgGM population aggregates.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| A_GEN_1 | WF_A | completed |  |
| A_GEN_2 | WF_A | completed |  |
| A_GEN_3 | WF_A | completed |  |
| A_GEN_4 | WF_A | completed |  |
| A_GEN_5 | WF_A | completed |  |
| A_SCORE | WF_A | completed |  |
| B_GEN_1 | WF_B | completed |  |
| B_GEN_2 | WF_B | completed |  |
| B_GEN_3 | WF_B | completed |  |
| B_GEN_4 | WF_B | completed |  |
| B_GEN_5 | WF_B | completed |  |
| B_SCORE | WF_B | completed |  |
| PACK | WF_A | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/50d08757c576f43acc7db461278b729f702faf3b`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

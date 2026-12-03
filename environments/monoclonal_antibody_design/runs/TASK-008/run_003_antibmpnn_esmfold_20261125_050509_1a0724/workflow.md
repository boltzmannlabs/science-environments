# Specialist workflow: Task 8

Run `run_003_antibmpnn_esmfold_20261125_050509_1a0724`; native session `20261125_050509_1a0724`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Same score pipeline. Reference ipTM remains higher than every candidate; sequence-compatibility improvement only.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| bundle | wf-a | completed |  |
| extract_and_e12 | wf-a | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/9ec004bfe1f6439186e1ad4b9beed3469078c6b9`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

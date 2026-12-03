# Specialist workflow: Task 21

Run `run_001_gearbind_bindddg_20261129_110304_c1a82b`; native session `20261129_110304_c1a82b`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Parent-specific signed correlations are near zero/negative; cross-target paper ranges are not matched PD1 parent baselines. Preparation sensitivity undefined.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| s0-acquire | wf01-clean-native | completed |  |
| s1-qc | wf02-prep-sensitivity | completed |  |
| s2-freeze | wf02-prep-sensitivity | completed |  |
| s3-score-5ggs | wf01-clean-native | completed |  |
| s3-score-6xkr | wf01-clean-native | completed |  |
| s4-evaluate | wf01-clean-native | completed |  |
| s4-freeze-scores | wf01-clean-native | completed |  |
| s5-package | wf01-clean-native | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/3260e609c225b1468cc7b40ce1abe74211de5a3f`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

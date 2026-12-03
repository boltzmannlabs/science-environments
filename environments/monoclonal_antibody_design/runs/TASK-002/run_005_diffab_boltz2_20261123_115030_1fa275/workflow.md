# Specialist workflow: Task 2

Run `run_005_diffab_boltz2_20261123_115030_1fa275`; native session `20261123_115030_1fa275`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Matched unmodified parent control. Not a win over published H5 AF3 reconstruction or campaign aggregates.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| S00-verify-inputs | WF1 | completed |  |
| S01-wf1-agcdr | WF1 | blocked | S01R-wf1-diffab-local |
| S01R-wf1-diffab-local | WF1 | blocked | S01R2-wf1-diffab-local |
| S01R2-wf1-diffab-local | WF1 | blocked | S01R3-wf1-diffab-local |
| S01R3-wf1-diffab-local | WF1 | completed |  |
| S02-wf1-antibmpnn | WF1 | blocked | S02R-wf1-diffab-seq-extract |
| S02R-wf1-diffab-seq-extract | WF1 | blocked | S02R2-wf1-seq-extract-parentfaithful |
| S02R2-wf1-seq-extract-parentfaithful | WF1 | blocked | S02R3-wf1-seq-extract-parentfaithful |
| S02R3-wf1-seq-extract-parentfaithful | WF1 | completed |  |
| S03-wf1-integrity | WF1 | completed |  |
| S04-wf1-boltz2 | WF1 | blocked | S04R-wf1-boltz2-local |
| S04R-wf1-boltz2-local | WF1 | completed |  |
| S05-wf1-metrics | WF1 | completed |  |
| S06-bundle | WF1 | blocked | S06R-bundle-reviewcorrected |
| S06R-bundle-reviewcorrected | WF1 | completed |  |
| WF2-HOLD-deferred | WF2-hold | completed |  |
| WF3-HOLD-deferred | WF3-hold | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/1160f9e69d2841f61f25de3fa9aceb315b301d10`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

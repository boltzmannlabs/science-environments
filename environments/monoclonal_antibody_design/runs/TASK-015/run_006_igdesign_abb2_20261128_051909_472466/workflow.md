# Specialist workflow: Task 15

Run `run_006_igdesign_abb2_20261128_051909_472466`; native session `20261128_051909_472466`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

REGIONAL gain only. No HCDR3, HCDR123 or whole-Fv gain under ABB2 or ABB3. Earlier negative conclusion referred to whole Fv.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| V3_ABB2 | REUSE_EVAL | completed |  |
| V3_ABB3 | REUSE_EVAL | completed |  |
| V3_DESIGNS | REUSE_DESIGN | completed |  |
| V3_E2 | CORRECT_E2 | blocked | V3_E2_SCOPED |
| V3_E2_SCOPED | CORRECT_E2 | completed |  |
| V3_PACKAGE_SCOPED | V3_PACKAGE | completed |  |
| V3_PACKAGE_STAGE | V3_PACKAGE | blocked | V3_PACKAGE_SCOPED |
| V3_PREP | REUSE_DESIGN | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/c0904faa5451b4c62c168d2c2754e0b7846f671f`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

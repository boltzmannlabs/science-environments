# Specialist workflow: Task 1

Run `run_003_igdesign_boltz2_20261123_115029_258435`; native session `20261123_115029_258435`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Matched full-ECD Boltz2 trimer + same pair-wise PRODIGY pipeline. Predicted energy only. D-008 does not improve mean pair ipTM; the report sentence grouping it among simultaneous ipTM wins is inconsistent with its numeric table.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| S0_prep_freeze | wf-a-igdesign-codesign | completed |  |
| S1_generate_igdesign | wf-a-igdesign-codesign | completed |  |
| S2_candidate_qc | wf-a-igdesign-codesign | completed |  |
| S3_ev0_reference_lane | wf-a-igdesign-codesign | blocked | S3_ev0_reference_lane_v2 |
| S3_ev0_reference_lane_v2 | wf-a-igdesign-codesign | completed |  |
| S5_structure_candidates | wf-a-igdesign-codesign | blocked | S5_structure_candidates_v2 |
| S5_structure_candidates_v2 | wf-a-igdesign-codesign | completed |  |
| S6_confidence_energy | wf-a-igdesign-codesign | completed |  |
| S7_retention_geometry | wf-a-igdesign-codesign | completed |  |
| S8_benchmark_shortlist_bundle | wf-a-igdesign-codesign | completed |  |
| S9_publish_env_package | wf-a-igdesign-codesign | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/c016ec9207de75a7980a0d85f2778660dd60597c`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

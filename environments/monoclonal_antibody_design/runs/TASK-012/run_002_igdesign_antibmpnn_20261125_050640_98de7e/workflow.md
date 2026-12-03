# Specialist workflow: Task 12

Run `run_002_igdesign_antibmpnn_20261125_050640_98de7e`; native session `20261125_050640_98de7e`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Small numerical difference; uncertainty overlaps (candidate SD ~0.029, control SD ~0.007-0.009). Not an established statistically significant improvement or cross-predictor benchmark win.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| EVAL_cells | wf-shared | blocked | EVAL_cells_v2 |
| EVAL_cells_v2 | wf-shared | completed |  |
| REPORT_bundle | wf-shared | blocked | REPORT_bundle_v2 |
| REPORT_bundle_v2 | wf-shared | completed |  |
| SN0_integrity | wf-shared | blocked | SN0_integrity_v2 |
| SN0_integrity_v2 | wf-shared | completed |  |
| SN1_igdesign_qualification | wf-shared | blocked | SN1_igdesign_qualification_v2 |
| SN1_igdesign_qualification_v2 | wf-shared | completed |  |
| SN2_antibmpnn_mask_gate | wf-shared | blocked | SN2_antibmpnn_mask_gate_v2 |
| SN2_antibmpnn_mask_gate_v2 | wf-shared | completed |  |
| SN3_harness | wf-shared | blocked | SN3_harness_v2 |
| SN3_harness_v2 | wf-shared | completed |  |
| SN4_boltz2_native_control | wf-shared | completed |  |
| STRUCT_boltz2 | wf-shared | blocked | STRUCT_boltz2_v2 |
| STRUCT_boltz2_v2 | wf-shared | completed |  |
| WFA_gen | wf-a-hcdr3-igdesign | blocked | WFA_gen_v2 |
| WFA_gen_v2 | wf-a-hcdr3-igdesign | failed | WFA_gen_v3 |
| WFA_gen_v3 | wf-a-hcdr3-igdesign | completed |  |
| WFB_gen | wf-b-hcdr123-igdesign | blocked | WFB_gen_v2 |
| WFB_gen_v2 | wf-b-hcdr123-igdesign | blocked | WFB_gen_v3 |
| WFB_gen_v3 | wf-b-hcdr123-igdesign | completed |  |
| WFC_gen | wf-c-hcdr3-antibmpnn | completed |  |
| WFD_gen | wf-d-hcdr123-antibmpnn | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/8e85d9d83415c4deb7363d5ac76f4611353cf28a`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

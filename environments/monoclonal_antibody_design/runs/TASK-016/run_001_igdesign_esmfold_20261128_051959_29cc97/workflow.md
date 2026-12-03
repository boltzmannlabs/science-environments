# Specialist workflow: Task 16

Run `run_001_igdesign_esmfold_20261128_051959_29cc97`; native session `20261128_051959_29cc97`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Matched local ESMFold control. Candidate Fv is 0.58815 vs native 1.29199. Gains are predictor-specific, not supported by ABB2 whole-Fv comparisons. Published native rows are protocol-qualification context.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| S0_identity_freeze | wfA_crystal_reference | completed |  |
| S1_generate_hcdr123 | wfA_crystal_reference | blocked | S1_generate_hcdr123_r1 |
| S1_generate_hcdr123_r1 | wfA_crystal_reference | failed | S1_generate_hcdr123_r2 |
| S1_generate_hcdr123_r2 | wfA_crystal_reference | failed | S1_generate_hcdr123_r3 |
| S1_generate_hcdr123_r3 | wfA_crystal_reference | failed | S1_generate_hcdr123_r4 |
| S1_generate_hcdr123_r4 | wfA_crystal_reference | completed |  |
| S1_generate_hcdr3 | wfA_crystal_reference | blocked | S1_generate_hcdr3_r1 |
| S1_generate_hcdr3_r1 | wfA_crystal_reference | blocked | S1_generate_hcdr3_r2 |
| S1_generate_hcdr3_r2 | wfA_crystal_reference | completed |  |
| S2_validity_shortlist | wfA_crystal_reference | blocked | S2_validity_shortlist_r1 |
| S2_validity_shortlist_r1 | wfA_crystal_reference | blocked | S2_validity_shortlist_r2 |
| S2_validity_shortlist_r2 | wfA_crystal_reference | blocked | S2_validity_shortlist_r3 |
| S2_validity_shortlist_r3 | wfA_crystal_reference | completed |  |
| S3_predictor_structures | wfA_crystal_reference | blocked | S3_predictor_structures_r1 |
| S3_predictor_structures_r1 | wfA_crystal_reference | blocked | S3_predictor_structures_r2 |
| S3_predictor_structures_r2 | wfA_crystal_reference | failed | S3_predictor_structures_r3 |
| S3_predictor_structures_r3 | wfA_crystal_reference | completed |  |
| S4_scrmsd_package | wfA_crystal_reference | blocked | S4_scrmsd_package_r1 |
| S4_scrmsd_package_r1 | wfA_crystal_reference | blocked | S4_scrmsd_package_r2 |
| S4_scrmsd_package_r2 | wfA_crystal_reference | blocked | S4_scrmsd_package_r4 |
| S4_scrmsd_package_r4 | wfA_crystal_reference | completed |  |
| S5_wfb_diagnostic | wfB_self_reference | blocked | S5_wfb_diagnostic_r1 |
| S5_wfb_diagnostic_r1 | wfB_self_reference | blocked | S5_wfb_diagnostic_r2 |
| S5_wfb_diagnostic_r2 | wfB_self_reference | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/94e67925db316cadbae3b9ffb72ca3d43cbdd4c7`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

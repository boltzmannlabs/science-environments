# Specialist workflow: Task 3

Run `run_005_diffab_igdesign_20261123_115029_42680d`; native session `20261123_115029_42680d`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

Matched H965 sequence comparator under this run's stack. Not the published AUROC, enrichment, Kd or reconstruction AAR.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| G1.C1_collect_dedup_gates | G1 | completed |  |
| G1.D1_diffab_arm | G1 | completed |  |
| G1.D2_igdesign_arm | G1 | completed |  |
| G1.E1_protenix_screening | G1 | completed |  |
| G1.E2_iface_metrics | G1 | completed |  |
| G1.E3_seqmetrics | G1 | completed |  |
| G1.E4_protenix_refinement | G1 | blocked | G1.E4_protenix_refinement_v2 |
| G1.E4_protenix_refinement_v2 | G1 | blocked | G1.E4_protenix_refinement_v3 |
| G1.E4_protenix_refinement_v3 | G1 | completed |  |
| G1.E5_boltz2_concordance | G1 | blocked | G1.E5_boltz2_concordance_v2 |
| G1.E5_boltz2_concordance_v2 | G1 | completed |  |
| G1.P0_input_freeze | G1 | completed |  |
| G1.R1_assemble_outputs | G1 | blocked | G1.R1_assemble_outputs_v2 |
| G1.R1_assemble_outputs_v2 | G1 | completed |  |
| G1.S1_selection_freeze | G1 | blocked | G1.S1_selection_freeze_v2 |
| G1.S1_selection_freeze_v2 | G1 | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/8042bd7a339329d9eef20d07c3c4e1f24abe83d7`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

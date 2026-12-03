# Specialist workflow: Task 19

Run `run_001_proteinmpnn_esmif1_20261129_110247_80cea0`; native session `20261129_110247_80cea0`.

MAIN executed scientific tools. The saved antibody specialist/coordinator hierarchy returned research, tool-scout, workflow, benchmark and independent-review handoffs. Actual native return IDs and review lineage are retained in the source execution records; the packaging process did not create agent runs.

## Scientific scope

All three same-method assay-specific correlations fall below their source rows: ProteinMPNN0.10248<0.13; ESM-IF1 0.12126<0.13; AntiFold0.17513<0.18.

## Execution stages

| Stage | Workflow | State | Superseded by |
|---|---|---|---|
| EVAL01 | wf_eval | completed |  |
| FREEZE02 | wf_eval | completed |  |
| PACK01 | wf_eval | completed |  |
| PREP00 | wf_mpnn | completed |  |
| SCORE_ANTIFOLD | wf_antifold | completed |  |
| SCORE_ESMIF | wf_esmif | completed |  |
| SCORE_MPNN | wf_mpnn | completed |  |

## Reproduction and evidence

Read the actual argv, cwd, inputs, parameters, outputs and recorded endpoint evidence in `@git/1b10584b9547a34bf5d458d90f4b80f85544a9e0`. Run-specific scripts are in `code`; paths and original SHA-256 values are mapped by `artifact_sources.csv`. Scripts preserve original execution recipes; external checkpoints/upstream packages must be supplied at their recorded revisions before any scientific rerun. No inference was performed to build this archive.

## Agent configuration

The added config has `subagent: true` as requested and retains the existing `use_subagent: true` convention. Model fields identify the final native MAIN model; historical model/provider records are in `full_config.json`. Per-packaged-run token allocation and a declared minute budget were not instrumented, so those compact fields are null. Session totals are explicitly scoped rather than relabelled run totals.

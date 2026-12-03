import json, hashlib, os
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

# ---- run_003 epitope_abgen (blocked) ----
R3=f"{E}/src/task_005_gal3bp_glycan_aware_interface_refinement/run_003_epitope_abgen_backbone"
os.makedirs(f"{R3}/logs",exist_ok=True)
open(f"{R3}/workflow.md","w").write("""# Workflow: run_003_epitope_abgen_backbone

**Task:** task_005_gal3bp_glycan_aware_interface_refinement
**Run ID:** run_003_epitope_abgen_backbone
**Status:** blocked

## Objective
Epitope-conditioned antibody backbone + sequence regeneration against the Gal-3BP E1-window using the platform epitope_abgen tool — the strongest redirect route for a borrowed non-binding scaffold (campaign lesson: conservative point-mutation design on a non-binding parent creates no interface; backbone regeneration is the route that can).

## Why blocked (status: blocked, decided_before_generation)

Evidence class: server-side hang. Three independent epitope_abgen submissions on this environment (2026-11-14, tasks 002/005 lanes) never produced output: result endpoint 404 "No Output Found" indefinitely, receipts state "unknown" — versus AntiBMPNN/Multimer jobs on the same account completing in minutes-to-hours. Per the standing stuck-job protocol, two-plus independent never-terminating instances of the same job type establish a server-side hang for that tool; closure evidence retained in the environment's task history (task_002 run_001_epitope_abgen record; task_005 lane attempts).

Missing prerequisite: a functioning epitope_abgen service. No local equivalent of epitope-conditioned backbone generation is installed (AgCDR-diff lane has its own blocker, see run_004).

Alternatives considered: resubmit a fourth time (rejected — blind resubmission against a documented hang class wastes credit); substitute RFdiffusion antibody conditioning (not installed locally at inference grade; platform tool absent).

What would permit execution: epitope_abgen service recovery, or a local epitope-conditioned backbone generator with verified checkpoint.

Resources: 1 platform job + evaluation, if unblocked.

Config: `../../../../configs/task_005_gal3bp_glycan_aware_interface_refinement/run_003_epitope_abgen_backbone.json`
""")
cfg3={
 "task_id":"task_005_gal3bp_glycan_aware_interface_refinement","run_id":"run_003_epitope_abgen_backbone","workflow_id":"epitope_abgen_backbone_redirect","status":"blocked",
 "lineage":{"parent_run":"gal3bp_results","relationship":"parallel distinct strategy (backbone regeneration class)","historical_components":[]},
 "task_requirements":{"objective":"epitope-conditioned backbone regeneration on E1 window","constraints":["same target construct","same matched evaluation"],"metrics":[]},
 "input_inventory":[],
 "workflow_plan":{"designed_strategies":4,"selected":2,"planning_table":[
   {"run_id":"run_003_epitope_abgen_backbone","strategy":"platform epitope_abgen epitope-conditioned regeneration","status":"blocked","reason":"3 independent 404-forever submissions (server-side hang class; standing stuck-job protocol closure evidence)","decided_before_generation":True,"candidates_generated":0,"tool_priority_level":1}],
  "stages":[]},
 "stages":[],
 "artifact_links":{"workflow_md":"src/task_005_gal3bp_glycan_aware_interface_refinement/run_003_epitope_abgen_backbone/workflow.md"},
 "completion_summary":{"non_execution_reason":"blocked: epitope_abgen server-side hang (3 independent jobs, receipts unknown, 404 forever); lane superseded by local generators run_002/run_004","remaining_requirements":["functioning epitope-conditioned backbone generator"],"last_update":"2026-11-15T09:10:00Z"}
}
os.makedirs(f"{E}/configs/task_005_gal3bp_glycan_aware_interface_refinement",exist_ok=True)
json.dump(cfg3,open(f"{E}/configs/task_005_gal3bp_glycan_aware_interface_refinement/run_003_epitope_abgen_backbone.json","w"),indent=1)
open(f"{R3}/run.yaml","w").write(f"task_id: task_005_gal3bp_glycan_aware_interface_refinement\nrun_id: run_003_epitope_abgen_backbone\nconfig: configs/task_005_gal3bp_glycan_aware_interface_refinement/run_003_epitope_abgen_backbone.json\nconfig_sha256_16: {sha(f'{E}/configs/task_005_gal3bp_glycan_aware_interface_refinement/run_003_epitope_abgen_backbone.json')[:16]}\nstatus: blocked\n")
open(f"{R3}/logs/execution_summary.md","w").write("""# execution_summary.md — run_003_epitope_abgen_backbone (retrospective, no execution)

Blocked before generation: platform epitope_abgen hung server-side on every submission from this environment (3 independent jobs, receipts "unknown", result endpoint 404 indefinitely; sibling AntiBMPNN/Multimer jobs completed normally on the same account — isolating the tool, not the account). Closure evidence retained in the environment task history. What would permit execution: service recovery or a local epitope-conditioned generator. No tool activity occurred in this run; no scientific artifacts created.

Links: [workflow.md](../workflow.md) | [config](../../../../configs/task_005_gal3bp_glycan_aware_interface_refinement/run_003_epitope_abgen_backbone.json)
""")

# ---- run_004 AgCDR (blocked) ----
R4=f"{E}/src/task_005_gal3bp_glycan_aware_interface_refinement/run_004_agcdr_backbone"
os.makedirs(f"{R4}/logs",exist_ok=True)
open(f"{R4}/workflow.md","w").write("""# Workflow: run_004_agcdr_backbone

**Task:** task_005_gal3bp_glycan_aware_interface_refinement
**Run ID:** run_004_agcdr_backbone
**Status:** blocked

## Objective
Local AgCDR-diff CDR backbone regeneration on the reference complex (antigen-context CDR loop resampling), then AntiBMPNN sequencing of regenerated backbones — the local backbone-diversification route.

## Why blocked (status: blocked, decided_before_generation)

1. Finetuned inference checkpoint absent: `/home/boltzmann10/gpu_job/checkpoints/interface_geometry/20260916_184746/best.pt` does not exist (verified on disk 2026-11-15). The repo ships training configs and a guarded training runner, but no ready inference checkpoint for CDR sampling.
2. The repo's own comparison scripts crash on dataset API mismatch (`AntibodyDataset.__init__() got an unexpected keyword argument 'data_dir'`, comparison_run_n5.log), i.e. the inference path is not currently runnable without engineering beyond this task's budget.

Alternatives considered: retrain to produce a checkpoint (out of budget — training runs are multi-hour GPU campaigns); pretrained rfd3 checkpoint is a general protein diffusion model, not the AgCDR antibody-antigen interface model — substituting it would not be AgCDR-diff.

What would permit execution: restoring the finetuned interface-geometry checkpoint (or training a new one) and an inference entry point compatible with the current dataset API.

Resources if unblocked: local GPU hours (sampling ~minutes) + AntiBMPNN + evaluation jobs.

Config: `../../../../configs/task_005_gal3bp_glycan_aware_interface_refinement/run_004_agcdr_backbone.json`
""")
cfg4={
 "task_id":"task_005_gal3bp_glycan_aware_interface_refinement","run_id":"run_004_agcdr_backbone","workflow_id":"agcdr_local_backbone","status":"blocked",
 "lineage":{"parent_run":"gal3bp_results","relationship":"parallel distinct strategy (local backbone regeneration class)","historical_components":[]},
 "task_requirements":{"objective":"AgCDR-diff CDR backbone regeneration + AntiBMPNN sequencing","constraints":["same target construct","same matched evaluation"],"metrics":[]},
 "input_inventory":[],
 "workflow_plan":{"designed_strategies":4,"selected":2,"planning_table":[
   {"run_id":"run_004_agcdr_backbone","strategy":"local AgCDR-diff backbone + AntiBMPNN sequencing","status":"blocked","reason":"finetuned checkpoint missing on disk; repo inference scripts crash on dataset API mismatch","decided_before_generation":True,"candidates_generated":0,"tool_priority_level":3}],
  "stages":[]},
 "stages":[],
 "artifact_links":{"workflow_md":"src/task_005_gal3bp_glycan_aware_interface_refinement/run_004_agcdr_backbone/workflow.md"},
 "completion_summary":{"non_execution_reason":"blocked: no runnable AgCDR-diff inference checkpoint on host (verified absent); inference scripts incompatible with current dataset API (crash log retained)","remaining_requirements":["finetuned interface-geometry checkpoint","working inference entry"],"last_update":"2026-11-15T09:10:00Z"}
}
json.dump(cfg4,open(f"{E}/configs/task_005_gal3bp_glycan_aware_interface_refinement/run_004_agcdr_backbone.json","w"),indent=1)
open(f"{R4}/run.yaml","w").write(f"task_id: task_005_gal3bp_glycan_aware_interface_refinement\nrun_id: run_004_agcdr_backbone\nconfig: configs/task_005_gal3bp_glycan_aware_interface_refinement/run_004_agcdr_backbone.json\nconfig_sha256_16: {sha(f'{E}/configs/task_005_gal3bp_glycan_aware_interface_refinement/run_004_agcdr_backbone.json')[:16]}\nstatus: blocked\n")
open(f"{R4}/logs/execution_summary.md","w").write("""# execution_summary.md — run_004_agcdr_backbone (retrospective, no execution)

Blocked before generation: finetuned AgCDR checkpoint verified absent on disk; the repo's own comparison/inference scripts fail on dataset API mismatch (crash log: /home/boltzmann10/rfdiffusion_antibody_finetune/comparison_run_n5.log). No scientific tool activity; no artifacts created. What would permit execution: restore/train the interface-geometry checkpoint + compatible inference entry.

Links: [workflow.md](../workflow.md) | [config](../../../../configs/task_005_gal3bp_glycan_aware_interface_refinement/run_004_agcdr_backbone.json)
""")
print("run_003 + run_004 blocked records written")
import hashlib, json, os
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
runj=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/run.json")
cfgj=os.path.join(A,"configs/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone.json")
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
rh, ch = h(runj), h(cfgj)
# update config json token/time estimates (run extended well beyond blocked closeout)
cfg={"use_subagent": False, "llm_model": "glm", "llm_version": "5.3",
     "tokens_used": {"input_output": "~950000", "cache_reads": "~14000000"},
     "time_budget": {"minutes": "~180"}}
json.dump(cfg, open(cfgj,"w"), indent=1)
ch=h(cfgj)
yaml=f"""task_id: task_014_fxi_igdesign_cdr_redesign
run_id: run_001_antibmpnn_fixed_backbone
config:
  path: ../../../results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/run.json
  sha256: {rh}
config_sha256_16: {rh[:16]}
status: completed
workflow_id: antibmpnn_fixed_backbone_cdr_redesign
consolidated_utc: '2026-11-16T17:45:00+00:00'
config_json: ../../../configs/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone.json
config_sha256: {ch}
"""
open(os.path.join(R,"run.yaml"),"w").write(yaml)
print("run.yaml updated; run.json sha256:", rh[:16], "config sha256:", ch[:16])

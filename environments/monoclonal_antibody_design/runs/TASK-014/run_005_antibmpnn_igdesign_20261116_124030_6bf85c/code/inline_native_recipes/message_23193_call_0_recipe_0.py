import json, os, hashlib
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
rp=f"{N}/results/{T}/run_001_antibmpnn_fixed_backbone/run.json"
d=json.load(open(rp))
d["evidence"]["tool_details"]="@src/inputs/execution_records/tool_details.json (retrospective reconstruction 2026-11-16T18:25Z from saved submission records; full_config.json bytes preserved)"
d["evidence"]["run_files"]="@src/inputs/execution_records/run_files.csv"
d["evidence"]["observable_events"]="@src/inputs/execution_records/observable_events.jsonl"
json.dump(d,open(rp,"w"),indent=1)
# refresh run.yaml
cfg=f"{N}/configs/{T}/run_001_antibmpnn_fixed_backbone.json"
yaml=f"""task_id: {T}
run_id: run_001_antibmpnn_fixed_backbone
config:
  path: ../../../results/{T}/run_001_antibmpnn_fixed_backbone/run.json
  sha256: {h(rp)}
config_sha256_16: {h(rp)[:16]}
status: completed
workflow_id: antibmpnn_fixed_backbone_cdr_redesign
consolidated_utc: '2026-11-16T18:30:00+00:00'
config_json: ../../../configs/{T}/run_001_antibmpnn_fixed_backbone.json
config_sha256: {h(cfg)}
"""
open(f"{N}/src/{T}/run_001_antibmpnn_fixed_backbone/run.yaml","w").write(yaml)
print("run.json + run.yaml refreshed")

import json, os, hashlib
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
ER=os.path.join(R,"inputs","execution_records")
# full_config = frozen planned payloads (no secrets)
fc={"planned_jobs":[
 {"job_name":"AntiBMPNN","scope":"hcdr3","experiment_data":{"input_path":"<upload receipt pending>","chains_to_design":["A"],"residue_positions_to_design":{"A":"97-109"},"generation_count":20}},
 {"job_name":"AntiBMPNN","scope":"hcdr123","experiment_data":{"input_path":"<upload receipt pending>","chains_to_design":["A"],"residue_positions_to_design":{"A":"26-33,51-58,97-109"},"generation_count":20}}]}
p=os.path.join(ER,"full_config.json"); json.dump(fc,open(p,"w"),indent=1)
fh=hashlib.sha256(open(p,'rb').read()).hexdigest()
runp=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/run.json")
d=json.load(open(runp)); d["evidence"]["original_config_sha256"]=fh; json.dump(d,open(runp,"w"),indent=1)
rh=hashlib.sha256(open(runp,'rb').read()).hexdigest()
cp=os.path.join(A,"configs/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone.json")
ch=hashlib.sha256(open(cp,'rb').read()).hexdigest()
yaml=f"""task_id: task_014_fxi_igdesign_cdr_redesign
run_id: run_001_antibmpnn_fixed_backbone
config:
  path: ../../../results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/run.json
  sha256: {rh}
config_sha256_16: {rh[:16]}
status: blocked
workflow_id: antibmpnn_fixed_backbone_cdr_redesign
consolidated_utc: '2026-11-16T15:30:00+00:00'
config_json: ../../../configs/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone.json
config_sha256: {ch}
"""
open(os.path.join(R,"run.yaml"),"w").write(yaml)
print("run_001 run.yaml written; full_config sha", fh[:16], "; run.json sha", rh[:16])

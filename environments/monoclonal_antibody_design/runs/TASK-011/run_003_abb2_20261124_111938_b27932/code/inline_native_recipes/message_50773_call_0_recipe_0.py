import os, json, hashlib
BASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
envroot='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
RUN='run_001_full_stack'
src=os.path.join(envroot,'src','task_011_il17a_igdesign_cdr_redesign',RUN)
res=os.path.join(envroot,'results','task_011_il17a_igdesign_cdr_redesign',RUN)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

# run.yaml
cfgsha=sha(os.path.join(envroot,'configs','task_011_il17a_igdesign_cdr_redesign',RUN+'.json'))
rjpath=os.path.join(res,'run.json')
runyaml=f"""task_id: task_011_il17a_igdesign_cdr_redesign
run_id: {RUN}
workflow_id: wf_il17a_full_stack
status: completed_computational_execution_review_pending
config:
  scientific:
    path: ../../../results/task_011_il17a_igdesign_cdr_redesign/{RUN}/run.json
    sha256: pending
  agent_settings:
    path: ../../../configs/task_011_il17a_igdesign_cdr_redesign/{RUN}.json
    sha256: {cfgsha}
workflow: workflow.md
logs:
- logs/agent_scientist_log.md
- logs/execution_summary.md
artifact_manifest: inputs/saved_artifacts.csv
"""
open(os.path.join(src,'run.yaml'),'w').write(runyaml)

# run.json (compact scientific config)
runjson={
 "schema_version":"compact-run-config-v2",
 "task_id":"task_011_il17a_igdesign_cdr_redesign",
 "run_id":RUN,
 "workflow_id":"wf_il17a_full_stack",
 "status":"completed_computational_execution_review_pending",
 "paths":{"src":f"src/task_011_il17a_igdesign_cdr_redesign/{RUN}",
          "results":f"results/task_011_il17a_igdesign_cdr_redesign/{RUN}"},
 "preparation":{
   "description":"Afasevikumab VH(123)/VL(108) from 6PPG chains H/L (exact CSV prefixes; verified); antigen chain F (IL-17F functional antigen by contact analysis 198/209 pairs<5A; chain G crystal-packing only); complex_hlf_6ppg.pdb 2567 atoms.",
   "original_configuration":"@src/inputs/execution_records/full_config.json",
   "submitted_requests":"@src/inputs/submitted_requests"},
 "stages":[
  {"purpose":"IgDesign HCDR3 masked native reconstruction","state":"completed","tools":[{"name":"IgDesign rev 70431eef local fp16","outputs":{"recorded_result":"1-shot AAR 0.5000; best-of-100 0.6875; 101 samples"}}],"depends_on":[]},
  {"purpose":"IgDesign HCDR123 masked native reconstruction","state":"completed","tools":[{"name":"IgDesign rev 70431eef local fp16","outputs":{"recorded_result":"1-shot 0.75/0.75/0.4375; best-of-100 0.875/1.000/0.6875"}}],"depends_on":[]},
  {"purpose":"AntiBMPNN HCDR3 redesign","state":"completed","tools":[{"name":"Boltzmann AntiBMPNN antibmpnn_020 (doc 6b05a35db5e9e7e2abe1d025)","outputs":{"recorded_result":"40 sequences, masks verified"}}],"depends_on":[]},
  {"purpose":"AntiBMPNN HCDR123 redesign","state":"completed","tools":[{"name":"Boltzmann AntiBMPNN antibmpnn_020 (doc 6b05a36d7fb17f3eac9cb5b6)","outputs":{"recorded_result":"40 sequences, masks verified"}}],"depends_on":[]},
  {"purpose":"Boltz2 Fv structural-consistency evaluation","state":"completed","tools":[{"name":"Boltz-2 x13 remote jobs","outputs":{"recorded_result":"13 models sequence-verified; native control Fv 0.6316 A; best candidate 0.8161 A"}}],"depends_on":["IgDesign HCDR3","IgDesign HCDR123","AntiBMPNN HCDR3","AntiBMPNN HCDR123"]},
  {"purpose":"Benchmark comparison","state":"completed","tools":[{"name":"local analysis","outputs":{"recorded_result":"41 comparison rows with scope labels"}}],"depends_on":["Boltz2 evaluation","AAR analyses"]}
 ],
 "inputs":{"input_files":["Afasevikumab-IL17A.csv","6ppg.pdb","complex_hlf_6ppg.pdb","masks.json","native_cdrs.json"]},
 "outputs":{"raw_files":[f for f in sorted(os.listdir(os.path.join(res,'raw')))],
            "structures":"@results/structures"},
 "outcome":{"status":"completed_computational_execution",
   "summary":"Native recovery HCDR3-only 0.5000/0.6875 (1-shot/best-of-100); HCDR123 1-shot 0.75/0.75/0.4375, best-of-100 0.875/1.000/0.6875. Boltz2 Fv scRMSD: native control 0.6316 A; 12 candidates 0.8161-1.4761 A; best igdesign_hcdr3_top1. Independent review pending (specialist snapshot blocker; see execution_records/specialist_dispatch_blocker.json)."},
 "artifact_links":{"workflow_md":"@src/workflow.md","config_json":f"configs/task_011_il17a_igdesign_cdr_redesign/{RUN}.json",
   "report_md":"@results/report.md","candidates":"@results/candidates.csv","shortlist":"@results/shortlist.csv",
   "sequences":"@results/sequences.fasta","metrics":"@results/metrics.csv","benchmark_comparison":"@results/benchmark_comparison.csv",
   "structures":"@results/structures","raw":"@results/raw","workflow":"@src/workflow.md",
   "logs":["@src/logs/agent_scientist_log.md","@src/logs/execution_summary.md"]},
 "evidence":{"tool_details":"@src/inputs/execution_records/full_config.json",
   "usage_basis":"session-level approximate attribution"}
}
json.dump(runjson, open(rjpath,'w'), indent=1)
# update run.yaml sha now that run.json exists
runyaml=runyaml.replace('sha256: pending', f'sha256: {sha(rjpath)}')
open(os.path.join(src,'run.yaml'),'w').write(runyaml)
print("run.json + run.yaml written; run.json sha:", sha(rjpath)[:16])
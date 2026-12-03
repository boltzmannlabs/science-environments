import os, shutil, json, hashlib
ENV="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
RID="run_001_subagent_20261128T051639Z"
# config record
os.makedirs(f"{ENV}/configs/task_013_c5_igdesign_cdr_redesign",exist_ok=True)
cfg={"use_subagent":True,"llm_model":"hy4-flash-free","llm_version":"2026-11","tokens_used":{"input_output":146262,"cache_reads":0},"time_budget":{"minutes":60}}
json.dump(cfg,open(f"{ENV}/configs/task_013_c5_igdesign_cdr_redesign/{RID}.json","w"),indent=2)
# source package
SRC=f"{ENV}/src/task_013_c5_igdesign_cdr_redesign/{RID}"
for d in ["code","inputs/execution_records/sampling_configs","logs"]:
    os.makedirs(SRC+"/"+d,exist_ok=True)
for f in os.listdir(RUN+"/code"):
    if f.endswith(".py"): shutil.copy2(RUN+"/code/"+f,SRC+"/code/"+f)
for f in ["5i5k_HLB.pdb","Eculizumab-C5.csv","masks.json","ag_crop.json"]:
    shutil.copy2(RUN+"/inputs/"+f,SRC+"/inputs/"+f)
for f in os.listdir(RUN+"/configs/sampling_configs"):
    shutil.copy2(RUN+"/configs/sampling_configs/"+f,SRC+"/inputs/execution_records/sampling_configs/"+f)
for f in os.listdir(RUN+"/logs"):
    shutil.copy2(RUN+"/logs/"+f,SRC+"/logs/"+f)
# execution records
json.dump(json.load(open(RUN+"/configs/stage_manifest.json")),open(SRC+"/inputs/execution_records/full_config.json","w"),indent=2)
json.dump({"generator":"IgDesign local fp16; ckpts igdesign_acvr2b_holdout + igmpnn_acvr2b_holdout",
           "evaluator":"ESMFold esmfold_v1; CA Kabsch on VH non-CDR + VL; same-predictor native comparator",
           "aar":"position-aligned length-mismatch-zero; native in evaluator"},open(SRC+"/inputs/execution_records/tool_details.json","w"),indent=2)
json.dump(json.load(open(RUN+"/execution/generation_receipts.json")),open(SRC+"/inputs/execution_records/job_state.csv.json","w"),indent=2)
# saved artifacts inventory
lines=["path,bytes,sha256"]
base_env=ENV
for rel,p in [("results",RUN+"/results/c5_results")]:
    for f in sorted(Path(p).rglob("*")) if False else []:
        pass
import pathlib
for f in sorted(pathlib.Path(RUN+"/results/c5_results").rglob("*")):
    if f.is_file():
        relpath=str(f.relative_to(RUN))
        lines.append(f"{relpath},{f.stat().st_size},{hashlib.sha256(f.read_bytes()).hexdigest()}")
open(SRC+"/inputs/saved_artifacts.csv","w").write("\n".join(lines)+"\n")
print("source package done:",len(lines)-1,"artifacts inventoried")

import json, hashlib, os, shutil
from pathlib import Path
ENV="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
RID="run_001_subagent_20261128T051639Z"
RD=Path(ENV)/"results/task_013_c5_igdesign_cdr_redesign"/RID
RD.mkdir(parents=True,exist_ok=True)
# copy bundle into results package
for f in sorted((RUN/"results/c5_results").rglob("*")):
    if f.is_file():
        rel=f.relative_to(RUN/"results/c5_results")
        dest=RD/rel; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(f,dest)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
m=json.load(open(RUN/"results/c5_results/metrics.json"))
runs=[]
for r in json.load(open(RUN/"execution/generation_receipts.json")):
    runs.append({"stage":r["sample_scope"],"tool":"IgDesign fp16","samples":r["rows"],"output_sha256":r["output_sha256"]})
run={"schema_version":"1.0","task_id":"task_013_c5_igdesign_cdr_redesign","run_id":RID,
     "workflow_id":"wf_igdesign_reference_backbone_reconstruction","status":"completed","scientific_execution_performed":True,
     "paths":{"src":f"src/task_013_c5_igdesign_cdr_redesign/{RID}","results":f"results/task_013_c5_igdesign_cdr_redesign/{RID}"},
     "preparation":{"inputs":m["inputs"],"verified_domains":{"vh":m["inputs"]["pdb"]["sha256"][:12],"vh_len":122,"vl_len":107}},
     "stages":[{"purpose":"pilot + 4 frozen generation executions","tools":[{"name":"IgDesign local fp16"}],"depends_on":[],
                "execution_records":runs}]+[
                {"purpose":"matched ESMFold prediction + scRMSD","tools":[{"name":"ESMFold esmfold_v1"}],"depends_on":["generation"]}],
     "outcome":{"total_samples":202,"candidates":4,"native_hcdr3_aar_1shot":0.4667,"hcdr3_pool_max_aar":0.6667,
                "best_candidate":"ig123_s084","best_candidate_fv_scrmsd_A":0.263,"self_check_scrmsd_A":0.0},
     "evidence":{"aar":m["aar"],"structural":m["structural_consistency"]},
     "artifact_links":{"report":"@results/report.md","shortlist":"@results/shortlist.csv","metrics":"@results/metrics.json",
                       "benchmark_comparison":"@results/benchmark_comparison.csv","sequences":"@results/designed_sequences.fasta"},
     "lineage":"independent campaign run; prior run_001_antibmpnn_matched and run_002_igdesign_reconstruction preserved"}
json.dump(run,open(RD/"run.json","w"),indent=2)
print("results package files:",sum(1 for f in RD.rglob('*') if f.is_file()))
print("run.json written:",sha(RD/"run.json")[:16])

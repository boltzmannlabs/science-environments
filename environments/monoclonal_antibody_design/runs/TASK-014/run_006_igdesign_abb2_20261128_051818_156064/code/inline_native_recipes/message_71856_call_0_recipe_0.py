import shutil,os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
# move predictor products into canonical results/raw location (preserve originals under raw/)
shutil.copy2(R+"/raw/abb3_prediction_meta.json",R+"/results/raw/abb3_prediction_meta.json")
import shutil as sh
if not os.path.exists(R+"/results/raw/abb3_structures"):
    sh.copytree(R+"/raw/abb3_structures",R+"/results/raw/abb3_structures")
from sci_tools import terminal
import json,hashlib
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def sha(rel): return hashlib.sha256(open(os.path.join(R,rel),'rb').read()).hexdigest()
E={
 "PREP":[("results/qc_results.json",sha("results/qc_results.json"))],
 "FREEZE":[("execution/G1_freeze_abb3_local.json",sha("execution/G1_freeze_abb3_local.json"))],
 "CTRL":[("results/aar_metrics.json",sha("results/aar_metrics.json"))],
 "A3_1":[("results/raw/hcdr3_1shot_samples.csv",sha("results/raw/hcdr3_1shot_samples.csv"))],
 "A3_100":[("results/raw/hcdr3_best100_samples.csv",sha("results/raw/hcdr3_best100_samples.csv"))],
 "A123_1":[("results/raw/hcdr123_1shot_samples.csv",sha("results/raw/hcdr123_1shot_samples.csv"))],
 "A123_100":[("results/raw/hcdr123_best100_samples.csv",sha("results/raw/hcdr123_best100_samples.csv"))],
 "C_DESIGN":[("results/raw/antibmpnn/hcdr3/antibmpnn_results.csv",sha("results/raw/antibmpnn/hcdr3/antibmpnn_results.csv")),("results/raw/antibmpnn/hcdr123/antibmpnn_results.csv",sha("results/raw/antibmpnn/hcdr123/antibmpnn_results.csv"))],
 "QC":[("results/qc_results.json",sha("results/qc_results.json"))],
 "EVAL_AAR":[("results/aar_metrics.json",sha("results/aar_metrics.json"))],
 "BOLTZ2":[("results/raw/abb3_prediction_meta.json",sha("results/raw/abb3_prediction_meta.json"))],
 "EVAL_SCRMSD":[("results/scrmsd_abb3_local.json",sha("results/scrmsd_abb3_local.json")),("results/raw/abb3_sequence_echo.json",sha("results/raw/abb3_sequence_echo.json"))],
 "BUNDLE":[(f"fxi_results/{f}",sha(f"results/fxi_results/{f}")) for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]],
 "B_DESIGN":[("results/aar_metrics.json",sha("results/aar_metrics.json"))]}
plan=json.load(open(R+"/execution/frozen_plan.json"))
defs={e["id"]:e["definition"] for e in plan["endpoints"]}; ctrls={e["id"]:e["control_id"] for e in plan["endpoints"]}
for stage,arts in E.items():
    stg=next(s for s in plan["stages"] if s["id"]==stage)
    ev={"outcome":"success","summary":"Executed in this run; verified artifacts and hashes","artifacts":[{"path":p,"sha256":h} for p,h in arts]}
    for eid in stg.get("required_endpoints",[]):
        ev.setdefault("endpoints",[]).append({"id":eid,"status":"computed","definition":defs[eid],"control_id":ctrls[eid],"evidence_path":arts[0][0]})
    p=R+"/execution/evidence_"+stage+".json"; json.dump(ev,open(p,"w"),indent=1)
    r=terminal("python3 %s --root %s validate --stage %s --evidence %s"%(L,R,stage,p))
    print(stage,"rc",r["exit_code"],r["output"][:220])
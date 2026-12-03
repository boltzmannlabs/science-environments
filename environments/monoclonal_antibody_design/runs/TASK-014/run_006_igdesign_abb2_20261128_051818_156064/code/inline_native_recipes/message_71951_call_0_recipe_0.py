from sci_tools import terminal
import json,hashlib,os
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
c=json.loads(terminal("python3 %s --root %s check-complete"%(L,R))["output"])
files=["results/fxi_results/designed_sequences.fasta","results/fxi_results/shortlist.csv","results/fxi_results/metrics.json","results/fxi_results/benchmark_comparison.csv","results/fxi_results/report.md",
       "results/aar_metrics.json","results/qc_results.json","results/scrmsd_abb3_local.json","results/panel.json","execution/G1_freeze_abb3_local.json","inputs/execution_records/boltz2_doc_ids.json"]
man={"task_id":"task_014_fxi_igdesign_cdr_redesign","run_id":"run_001_subagent_20261128T051639Z",
     "plan_sha256":c["plan_sha256"],"results_sha256":c["results_sha256"],
     "files":{f:hashlib.sha256(open(R+"/"+f,'rb').read()).hexdigest() for f in files},
     "scope_corrections":{"A3_1":0.6923076923076923,"A3_100":0.8461538461538461,"A123_1":0.7241379310344828,"A123_100":0.7931034482758621},
     "review_required_after":"2026-11-28T15:00:00Z"}
p=R+"/review/final_manifest.json";os.makedirs(R+"/review",exist_ok=True);json.dump(man,open(p,"w"),indent=1)
print("manifest",p,hashlib.sha256(open(p,'rb').read()).hexdigest())
print(json.dumps(man["scope_corrections"],indent=1))
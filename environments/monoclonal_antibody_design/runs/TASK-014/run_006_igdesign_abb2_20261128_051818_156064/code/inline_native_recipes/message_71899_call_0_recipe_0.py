from sci_tools import terminal
import json,hashlib,os
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
c=json.loads(terminal("python3 %s --root %s check-complete"%(L,R))["output"])
print("plan",c["plan_sha256"],"results",c["results_sha256"])
for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]:
    p=R+"/results/fxi_results/"+f; print(f,hashlib.sha256(open(p,'rb').read()).hexdigest(),os.path.getsize(p))
for f in ["results/scrmsd_abb3_local.json","results/aar_metrics.json","results/qc_results.json","execution/G1_freeze_abb3_local.json"]:
    p=R+"/"+f; print(f,hashlib.sha256(open(p,'rb').read()).hexdigest())
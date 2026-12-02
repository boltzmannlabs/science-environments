from sci_tools import terminal
import json,hashlib,os
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
# disposition the coordinator/reviewer findings from final review via import-return if useful: they're in the review artifact; record decision for traceability
import subprocess
rev=json.load(open(R+"/review/final_result_review.json"))
recs=[{"worker":"monoclonal-evidence-reviewer-v2","native_run_id":rev["native_run_id"]}]
print("final review items statuses:",[i["status"] for i in rev["items"]])
print("alias same file:",os.path.samefile(R+"/fxi_results",R+"/results/fxi_results"))
for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]:
    p=R+"/results/fxi_results/"+f
    print(f,os.path.getsize(p),hashlib.sha256(open(p,'rb').read()).hexdigest()[:16])
print("ledger:",terminal("python3 %s --root %s check-complete"%(L,R))["output"].strip())
print("jobs preserved:",len(json.load(open(R+"/inputs/execution_records/boltz2_doc_ids.json"))["doc_ids"]))
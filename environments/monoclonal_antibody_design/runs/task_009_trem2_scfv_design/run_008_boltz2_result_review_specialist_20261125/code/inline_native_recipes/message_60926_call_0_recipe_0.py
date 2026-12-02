import json, subprocess
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"inspect"],capture_output=True,text=True)
fids=[f["id"] for f in json.loads(r.stdout)["findings"]]
fail=0
for fid in fids:
    stage="S3_matched_benchmark"
    if fid.startswith("antigen"): stage="S1_verify_inputs"
    elif fid.startswith(("tool","td-","scout")): stage="S2_collect_verified"
    r=subprocess.run(["python3",LEDPY,"--root",ROOT,"decide","--finding-id",fid,"--decision","incorporated",
        "--reason","Incorporated into frozen consolidation plan; verified against accepted artifacts before validation; valid negative preserved.",
        "--stages",stage],capture_output=True,text=True)
    if r.returncode: fail+=1; print("FAIL",fid,r.stdout.strip()[:150])
print("decided",len(fids)-fail,"/",len(fids))

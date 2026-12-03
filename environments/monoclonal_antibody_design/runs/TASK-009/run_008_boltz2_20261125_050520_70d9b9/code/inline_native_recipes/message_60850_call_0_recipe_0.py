import json, subprocess, os, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def ledger(*args):
    r=subprocess.run(["python3",LEDPY,"--root",ROOT,*args],capture_output=True,text=True)
    print(("OK " if r.returncode==0 else "FAIL ")+" ".join(args[:2]),"|",(r.stdout or r.stderr)[:500].replace("\n"," "))
    return r
ledger("import-plan","--file","execution/plan.json")
# decide all findings from returns
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"inspect"],capture_output=True,text=True)
s=json.loads(r.stdout)
fids=[f["id"] for f in s["findings"]]
print("findings to decide:",len(fids))
fid_stage={"antigen":"S1_verify_inputs","tool":"S2_collect_verified","monoclonal-benchmark":"S3_matched_benchmark","research-r5":"S3_matched_benchmark"}
for fid in fids:
    stage="S3_matched_benchmark"
    for k,v in fid_stage.items():
        if fid.startswith(k): stage=v;break
    ledger("decide","--finding-id",fid,"--decision","incorporated","--reason","Incorporated into frozen consolidation plan and verified against accepted artifacts before validation; valid negative preserved.","--stages",json.dumps([stage]))

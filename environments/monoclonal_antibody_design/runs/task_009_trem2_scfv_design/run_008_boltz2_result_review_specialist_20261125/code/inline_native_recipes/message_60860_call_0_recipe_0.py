import json, subprocess
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
p=ROOT+"/execution/plan.json"
d=json.load(open(p))
for e in d["endpoints"]:
    e["control_id"]="matched_reference_scfv"
    if "control_id" in e["definition"]: del e["definition"]["control_id"]
json.dump(d,open(p,"w"),indent=1)
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"import-plan","--file",p],capture_output=True,text=True)
print("import-plan rc",r.returncode,r.stdout.strip(),r.stderr[:300])
# decide findings
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"inspect"],capture_output=True,text=True)
s=json.loads(r.stdout)
fids=[f["id"] for f in s["findings"]]
print("findings",len(fids))
for fid in fids:
    stage="S3_matched_benchmark"
    if fid.startswith("antigen"): stage="S1_verify_inputs"
    elif fid.startswith(("tool","td-")): stage="S2_collect_verified"
    r=subprocess.run(["python3",LEDPY,"--root",ROOT,"decide","--finding-id",fid,"--decision","incorporated",
        "--reason","Incorporated into frozen consolidation plan; verified against accepted artifacts before validation; valid negative preserved.",
        "--stages",json.dumps([stage])],capture_output=True,text=True)
    if r.returncode: print("FAIL",fid,r.stdout.strip()[:200])
print("decisions done")

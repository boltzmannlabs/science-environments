import json, subprocess, os, hashlib, shutil
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def ledger(*args):
    r=subprocess.run(["python3",LEDPY,"--root",ROOT,*args],capture_output=True,text=True)
    print("$",args,"-> rc",r.returncode)
    print((r.stdout or "")[:800]); 
    if r.stderr: print("ERR",r.stderr[:800])
    return r
# Backup existing wrapper before reformatting
src=ROOT+"/research/leaf_returns/monoclonal-benchmark-analyst.json"
shutil.copy(src, src+".wrapper_backup")
# Build schema-2.0 record from wrapper preserving findings
w=json.load(open(src))
findings=w["findings"]
# normalize fields if needed
rec={
 "schema_version":"2.0","task_id":"task_009_trem2_scfv_design","run_id":"run_005",
 "native_run_id":"sa-2-2f884c1c","phase":"research","worker":"monoclonal-benchmark-analyst",
 "status":"completed","scientific_execution_performed":False,"findings":findings,
 "artifacts":[{"path":ROOT+"/research/benchmark_protocol.md",
               "sha256":hashlib.sha256(open(ROOT+"/research/benchmark_protocol.md","rb").read()).hexdigest()}],
 "blockers":[],"next_action":"MAIN: use frozen matched Boltz2 protocol; preserve negative outcome."
}
# fill finding required fields if missing
for i,f in enumerate(rec["findings"]):
    f.setdefault("finding_id",f"monoclonal-benchmark-analyst:research:f{i+1}")
    f.setdefault("basis","artifact_observed")
    f.setdefault("uncertainty","Matched settings must be reused exactly; see benchmark_protocol.md")
    f.setdefault("affected_stages",["benchmark"])
    f.setdefault("owner","MAIN")
json.dump(rec,open(src,"w"),indent=1)
print("benchmark record written, findings",len(rec["findings"]))

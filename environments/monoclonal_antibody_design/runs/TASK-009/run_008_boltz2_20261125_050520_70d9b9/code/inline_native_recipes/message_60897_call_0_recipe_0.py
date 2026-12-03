import json, subprocess, hashlib, os
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
p=ROOT+"/execution/plan.json"
d=json.load(open(p))
st={s["id"]:s for s in d["stages"]}
agg="src/aggregate_trem2_results.py"
st["S2_collect_verified"]["inputs"]=[{"path":agg,"sha256":sha(ROOT+"/"+agg)}]
st["S3_matched_benchmark"]["inputs"]=[{"path":"execution/S2_collection_manifest.json","sha256":sha(ROOT+"/execution/S2_collection_manifest.json")}]
st["S4_emit_bundle"]["inputs"]=[{"path":"execution/S3_benchmark_evidence.json","sha256":sha(ROOT+"/execution/S3_benchmark_evidence.json")}] if os.path.exists(ROOT+"/execution/S3_benchmark_evidence.json") else [{"path":agg,"sha256":sha(ROOT+"/"+agg)}]
json.dump(d,open(p,"w"),indent=1)
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"import-plan","--file",p],capture_output=True,text=True)
print("import-plan",r.returncode,r.stdout.strip(),r.stderr[:300])

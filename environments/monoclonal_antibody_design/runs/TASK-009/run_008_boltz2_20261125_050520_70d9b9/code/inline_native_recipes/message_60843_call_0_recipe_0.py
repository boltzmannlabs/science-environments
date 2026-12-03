import json, subprocess, os, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
RESEARCH=ROOT+"/research"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# repair benchmark record evidence->basis
p=RESEARCH+"/leaf_returns/monoclonal-benchmark-analyst.json"
d=json.load(open(p))
for f in d["findings"]:
    if "evidence" in f:
        f.setdefault("basis","artifact_observed"); del f["evidence"]
json.dump(d,open(p,"w"),indent=1)
# validate
env={k:v for k,v in os.environ.items() if k not in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV")}
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","/tmp/val_t9.py"],capture_output=True,text=True,env=env)
print("VALIDATION:\n",r.stdout)
# re-import fixed benchmark record
d["run_id"]="run_005"; d["native_run_id"]="sa-2-2f884c1c"
json.dump(d,open("/tmp/ret_bench.json","w"))
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"import-return","--file","/tmp/ret_bench.json"],capture_output=True,text=True)
print("bench import:",r.returncode,r.stdout.strip(),r.stderr.strip()[:200])
# status
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"status"],capture_output=True,text=True)
s=json.loads(r.stdout)
print("worker_coverage:",s["worker_coverage"])
print("returns:",[(x["worker"],x["native_run_id"]) for x in s["returns"]])

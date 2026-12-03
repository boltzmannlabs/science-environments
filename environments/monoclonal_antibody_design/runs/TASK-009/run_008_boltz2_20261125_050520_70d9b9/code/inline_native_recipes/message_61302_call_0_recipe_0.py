import json, hashlib, os, subprocess
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
for rel in ["result_review/reviewer_preflight_return.json","result_review/preflight_readiness_report.md","result_review/reviewer_research_return.json"]:
    p=ROOT+"/"+rel
    print(rel,"exists",os.path.exists(p),"sha",sha(p) if os.path.exists(p) else "-")
p=ROOT+"/result_review/reviewer_preflight_return.json"
d=json.load(open(p))
for k in ["schema_version","task_id","run_id","native_run_id","phase","worker","status","scientific_execution_performed","verdict","next_action"]:
    print(f"  {k}:",d.get(k))
print("findings#",len(d.get("findings",[])),"blockers",d.get("blockers"))
print("artifacts",d.get("artifacts"))
# formal validation
env={k:v for k,v in os.environ.items() if k not in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV")}
script=f'''
import json
from jsonschema import Draft202012Validator
schema=json.load(open("/home/boltzmann10/.sci/skills/monoclonal-research-handoffs/references/research-handoff.schema.json"))
v=Draft202012Validator(schema)
d=json.load(open("{p}"))
errs=sorted(v.iter_errors(d),key=lambda e:list(e.path))
print("VALID" if not errs else "INVALID",[str(e)[:150] for e in errs[:5]])
'''
open("/tmp/val_pf.py","w").write(script)
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","/tmp/val_pf.py"],capture_output=True,text=True,env=env)
print("SCHEMA:",r.stdout.strip(),r.stderr[:300])

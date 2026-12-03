import json, subprocess, glob
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
# formal validation with conda base python (has jsonschema)
schema="/home/boltzmann10/.sci/skills/monoclonal-research-handoffs/references/research-handoff.schema.json"
script=f'''
import json, glob
from jsonschema import Draft202012Validator
schema=json.load(open("{schema}"))
v=Draft202012Validator(schema)
for p in glob.glob("{root}/research/leaf_returns/*.json")+["{root}/research/research_handoff_run005.json"]:
    try:
        d=json.load(open(p))
        errs=sorted(v.iter_errors(d), key=lambda e:e.path)
        print(("VALID" if not errs else "INVALID"), p.split("/")[-1], "worker=",d.get("worker"), "errors=", [str(e)[:120] for e in errs[:4]])
    except Exception as e:
        print("PARSE_ERR",p,e)
'''
open("/tmp/val_t9.py","w").write(script)
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","/tmp/val_t9.py"],capture_output=True,text=True)
print(r.stdout, r.stderr)

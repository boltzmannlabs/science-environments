from sci_tools import read_file
import json
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/research/"
for f in ["antigen_dossier.json","preflight_review.json"]:
    print("=====",f)
    print(read_file(R+f)["content"][:16000])
p=json.load(open(R+"workflow_portfolio.json"))
print("===== portfolio keys:",list(p.keys()))
for w in p.get("workflows",[]):
    print(json.dumps(w,indent=1)[:4000])
print("===== portfolio freeze/priority =====")
for k in p:
    if k!="workflows": print(k, json.dumps(p[k],indent=1)[:6000])
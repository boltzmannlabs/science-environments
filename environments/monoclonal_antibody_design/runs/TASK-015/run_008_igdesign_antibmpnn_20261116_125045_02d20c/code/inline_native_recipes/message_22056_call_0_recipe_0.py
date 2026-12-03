import json, hashlib
ENV="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_015_il36r_igdesign_cdr_redesign"
rid="run_004_antibmpnn_hcdr123_redesign"
res=f"{ENV}/results/{T}/{rid}"; src=f"{ENV}/src/{T}/{rid}"
def sha(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for c in iter(lambda: f.read(65536), b""):
            h.update(c)
    return h.hexdigest()
rj=json.load(open(f"{res}/run.json"))
rj["outcome"]["summary"]="40 designed HCDR123 variants; all mask checks pass; top by score 0.7115 (sample 17); feeds run_005 panel"
open(f"{res}/run.json","w").write(json.dumps(rj,indent=1)+"\n")
p=f"{res}/report.md"; txt=open(p).read()
txt=txt.replace("0.8013","0.7115").replace("sample 29","sample 17")
open(p,"w").write(txt)
ry=json.load(open(f"{src}/run.yaml"))
ry["key_results"]="40 designed HCDR123 variants; all mask checks pass; top by score 0.7115 (sample 17); feeds run_005 panel"
ry["config"]["sha256"]=sha(f"{res}/run.json")
open(f"{src}/run.yaml","w").write(json.dumps(ry,indent=1)+"\n")
txt=open(p).read()
assert "0.7115" in txt and "0.8013" not in txt, "report fix failed"
print("run_004 corrected; run.yaml run.json sha:", ry["config"]["sha256"][:16])

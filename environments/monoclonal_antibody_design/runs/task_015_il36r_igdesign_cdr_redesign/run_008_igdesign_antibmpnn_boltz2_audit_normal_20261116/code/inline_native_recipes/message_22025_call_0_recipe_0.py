import json, hashlib, os
ENV="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_015_il36r_igdesign_cdr_redesign"
rid="run_004_antibmpnn_hcdr123_redesign"
res=f"{ENV}/results/{T}/{rid}"; src=f"{ENV}/src/{T}/{rid}"
# fix run.json
rj=json.load(open(f"{res}/run.json"))
rj["outcome"]["summary"]="40 designed HCDR123 variants; all mask checks pass; top by score 0.7115 (sample 17); feeds run_005 panel"
open(f"{res}/run.json","w").write(json.dumps(rj,indent=1)+"\n")
# fix report.md
p=f"{res}/report.md"; txt=open(p).read()
txt=txt.replace("Score range ","Score range ").replace("best sample {r4best", "best sample {r4best")  # no-op guard
txt=txt.replace("0.8013","0.7115").replace("sample 29","sample 17")
open(p,"w").write(txt)
# refresh run.yaml hash of run.json
def sha(p):
    h=hashlib.sha256()
    [h.update(c) for c in iter(lambda: open(p,'rb').read(65536), b"")]
    return h.hexdigest()
ry=json.load(open(f"{src}/run.yaml"))
ry["key_results"]="40 designed HCDR123 variants; all mask checks pass; top by score 0.7115 (sample 17); feeds run_005 panel"
ry["config"]["sha256"]=sha(f"{res}/run.json")
open(f"{src}/run.yaml","w").write(json.dumps(ry,indent=1)+"\n")
# verify report contains grounded numbers now
txt=open(p).read()
assert "0.7115" in txt and "17" in txt and "0.8013" not in txt
print("run_004 corrected: report + run.json + run.yaml consistent (best sample 17, score 0.7115)")

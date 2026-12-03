import hashlib, json, os
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
def h(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ok=True
for run in ("run_001_antibmpnn_fixed_backbone","run_002_igdesign_native_reconstruction"):
    src=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign",run)
    res=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign",run)
    y=open(os.path.join(src,"run.yaml")).read()
    rj=h(os.path.join(res,"run.json")); cj=h(os.path.join(A,"configs/task_014_fxi_igdesign_cdr_redesign",run+".json"))
    m1=rj in y; m2=cj in y; m3=os.path.exists(os.path.join(res,"report.md"))
    st=json.load(open(os.path.join(res,"run.json")))["status"]
    print(run, "status:",st, "| run.json hash:", m1, "| config hash:", m2, "| report:", m3)
    ok &= m1 and m2 and m3 and st in ("completed","blocked")
print("ALL PASS" if ok else "FAIL")
# bundle spot checks
import csv
c=list(csv.DictReader(open(os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/candidates.csv"))))
s=list(csv.DictReader(open(os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/shortlist.csv"))))
stn=os.listdir(os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/structures"))
print("run_001 candidates:",len(c),"shortlist:",len(s),"structures:",len(stn))
print("run_002 structures:",len(os.listdir(os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/structures"))))

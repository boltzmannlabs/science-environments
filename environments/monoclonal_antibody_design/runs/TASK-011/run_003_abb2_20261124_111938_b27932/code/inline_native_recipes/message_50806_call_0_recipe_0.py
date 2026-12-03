# figures via matplotlib (conda base has it)
import subprocess, json
code='''
import json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
TASK="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign"
FIG="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_011_il17a_igdesign_cdr_redesign/figures"
met=json.load(open(f"{TASK}/results/raw/boltz2_metrics.json"))["results"]
a3=json.load(open(f"{TASK}/results/raw/igdesign_hcdr3_aar.json"))
a123=json.load(open(f"{TASK}/results/raw/igdesign_hcdr123_aar.json"))
fig,ax=plt.subplots(1,2,figsize=(11,4))
# left: AAR
scopes=["HCDR3","HCDR123"]
one=[a3["one_shot"]["hcdr3_aar"], (a123["one_shot"]["hcdr1_aar"]+a123["one_shot"]["hcdr2_aar"]+a123["one_shot"]["hcdr3_aar"])/3]
best=[a3["pool_summary"]["hcdr3"]["max"], (a123["pool_summary"]["hcdr1"]["max"]+a123["pool_summary"]["hcdr2"]["max"]+a123["pool_summary"]["hcdr3"]["max"])/3]
x=[0,1]; w=0.35
ax[0].bar([i-w/2 for i in x],one,w,label="1-shot")
ax[0].bar([i+w/2 for i in x],best,w,label="best-of-100")
ax[0].set_xticks(x); ax[0].set_xticklabels(scopes); ax[0].set_ylim(0,1)
ax[0].set_ylabel("AAR (mean per CDR / HCDR3)"); ax[0].legend(); ax[0].set_title("IgDesign native recovery")
# right: Fv scRMSD
ids=sorted(met.keys(), key=lambda k: met[k]["fv_scrmsd"])
vals=[met[i]["fv_scrmsd"] for i in ids]
cols=["#444" if i=="native_reference" else "#1f77b4" for i in ids]
ax[1].barh(range(len(ids)),vals,color=cols)
ax[1].set_yticks(range(len(ids))); ax[1].set_yticklabels([i.replace("_","\\n") if False else i for i in ids],fontsize=6)
ax[1].invert_yaxis(); ax[1].set_xlabel("Fv scRMSD (A)")
ax[1].set_title("Boltz2 Fv vs experimental 6PPG")
plt.tight_layout(); plt.savefig(f"{FIG}/results_comparison.png",dpi=150)
print("figure1 saved")
fig2,ax2=plt.subplots(figsize=(7,4))
counts={"IgDesign hcdr3":101,"IgDesign hcdr123":101,"AntiBMPNN hcdr3":40,"AntiBMPNN hcdr123":40}
stages=["Generation\\n(IgDesign)","Generation\\n(AntiBMPNN)","Evaluation\\n(Boltz-2)"]
gen=[202,80]; ev=[13]
ax2.bar([0,1],gen,color="#1f77b4"); ax2.bar([2],ev,color="#2ca02c")
ax2.set_xticks([0,1,2]); ax2.set_xticklabels(stages); ax2.set_ylabel("sequences / models")
for i,v in enumerate(gen): ax2.text(i,v+3,str(v),ha="center")
ax2.text(2,ev[0]+3,"13",ha="center")
ax2.set_title("Workflow volumes: 282 generated sequences -> 13 evaluated Fv models")
plt.tight_layout(); plt.savefig(f"{FIG}/workflow_results.png",dpi=150)
print("figure2 saved")
'''
r=subprocess.run(['/home/boltzmann10/anaconda3/bin/python','-c',code],capture_output=True,text=True)
print(r.stdout, r.stderr[-500:] if r.returncode else '')
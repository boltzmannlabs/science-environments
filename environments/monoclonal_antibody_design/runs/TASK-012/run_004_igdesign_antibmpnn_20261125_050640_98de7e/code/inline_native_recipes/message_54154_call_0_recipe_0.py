import hashlib, os
base="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
files=[
 "acvr2b_results/shortlist_v2.csv","acvr2b_results/metrics_v2.json",
 "acvr2b_results/metrics_aar_v2.json","acvr2b_results/metrics_scrmsd_v2.json",
 "acvr2b_results/benchmark_comparison_v2.csv","acvr2b_results/report_v2.md",
 "acvr2b_results/designed_sequences_v2.fasta","acvr2b_results/candidates_v3.csv",
 "acvr2b_results/shortlist_v3.csv",
 "inputs/5ngv.pdb","inputs/Bimagrumab-ACVR2B.csv",
 "research/protocols/benchmark_protocol_task_012.md",
]
import json
man={}
for rel in files:
    p=os.path.join(base,rel)
    if os.path.exists(p):
        man[rel]={"sha256":hashlib.sha256(open(p,'rb').read()).hexdigest(),"bytes":os.path.getsize(p)}
    else:
        man[rel]={"error":"MISSING"}
print(json.dumps(man,indent=2))
# write manifest file for the reviewer
open(os.path.join(base,"acvr2b_results","RESULT_MANIFEST_review.json"),"w").write(json.dumps(man,indent=2)+"\n")

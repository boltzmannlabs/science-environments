import json,os,shutil,hashlib
P="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task14/verified-original-five-returns.json"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
D=R+"/research/repair_returns"
os.makedirs(R+"/research/evidence",exist_ok=True)
# copy referenced external files into task root (bounded set)
copies={
 "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task14/repair_packet.json":"research/evidence/repair_packet.json",
 "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task14/verified-original-five-returns.json":"research/evidence/verified-original-five-returns.json",
 "/home/boltzmann10/.sci/cache/scratch/rev_task14_readiness.json":"research/evidence/rev_task14_readiness.json",
 "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/code/run_abb3_lib.py":"research/evidence/run_abb3_lib.py",
}
for src,rel in copies.items():
    dst=os.path.join(R,rel)
    if os.path.isfile(src) and not os.path.exists(dst): shutil.copy2(src,dst)
for f in sorted(os.listdir(D)):
    p=os.path.join(D,f)
    d=json.load(open(p))
    newarts=[];meta=[]
    for a in d["artifacts"]:
        orig=a["path"]
        if orig in copies and os.path.isfile(os.path.join(R,copies[orig])):
            rel=copies[orig]
            newarts.append({"path":rel,"sha256":hashlib.sha256(open(os.path.join(R,rel),'rb').read()).hexdigest()})
            meta.append({"original_path":orig,"task_copy":rel})
        elif orig.startswith(R):
            rel=os.path.relpath(orig,R)
            newarts.append({"path":rel,"sha256":hashlib.sha256(open(orig,'rb').read()).hexdigest()})
        else: meta.append({"original_path":orig,"status":"external_reference_not_task_owned"})
    d["artifacts"]=newarts
    d["external_artifact_references"]=meta
    json.dump(d,open(p,"w"),indent=1)
    print(f,"task artifacts",len(newarts),"external",len(meta))
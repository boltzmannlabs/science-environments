import json, os
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design"
seqs={}
for run in sorted(os.listdir(E)):
    d=os.path.join(E,run)
    if not os.path.isdir(d): continue
    hid=None;chunks=[]
    for l in open(os.path.join(d,"sequences.fasta")):
        l=l.strip()
        if l.startswith(">"):
            if hid: seqs.setdefault(hid,"".join(chunks))
            hid=l[1:].split()[0];chunks=[]
        elif l: chunks.append(l)
    if hid: seqs.setdefault(hid,"".join(chunks))
ref=seqs["reference_golden-gecko-stone"]
ref2=[v for k,v in seqs.items() if k.startswith("reference_scFv_TREM2")][0]
print("two references identical:",ref==ref2, "len",len(ref))
# all candidate edit counts vs ref
for hid,s in seqs.items():
    if "reference" in hid: continue
    diff=sum(1 for a,b in zip(ref,s) if a!=b)
    print(f"  {hid[:38]:38s} edits={diff}")
